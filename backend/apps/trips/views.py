import logging
from drf_spectacular.utils import extend_schema

from django.utils import timezone
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.analytics.metrics import TRIP_DURATION_SECONDS, TRIP_STARTED_TOTAL
from apps.analytics.logging import log_event
from apps.analytics.tasks import compute_fatigue_score
from apps.trips.serializers import EndTripRequestSerializer

from .models import Trip
from .serializers import TripSerializer

logger = logging.getLogger(__name__)


class StartTripView(APIView):
    def post(self, request):
        trip = Trip.objects.create(user=request.user,  status=Trip.Status.ACTIVE,
            started_at=timezone.now())
        TRIP_STARTED_TOTAL.inc()
        log_event(logger, "trip_started", trip_id=str(trip.id), user_id=request.user.id)
        print("trip id", trip.id)
        return Response(TripSerializer(trip).data, status=status.HTTP_201_CREATED)

@extend_schema(
        request=EndTripRequestSerializer,
        responses=TripSerializer
    )

class EndTripView(APIView):

    def post(self, request):
        serializer = EndTripRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        trip_id = serializer.validated_data["trip_id"]
        print("trip_id:", trip_id)
        print("user:", request.user.id)

        try:
            trip = Trip.objects.get(
                id=trip_id,
                user=request.user,
                status=Trip.Status.ACTIVE
            )
        except Trip.DoesNotExist:
            return Response({"detail": "Active trip not found"}, status=404)

        trip.ended_at = timezone.now()
        trip.status = Trip.Status.ENDED
        trip.save(update_fields=["ended_at", "status"])

        TRIP_DURATION_SECONDS.observe((trip.ended_at - trip.started_at).total_seconds())

        try:
            compute_fatigue_score.delay(str(trip.id))
        except Exception as exc:
            log_event(logger, "fatigue_score_enqueue_failed",
                       trip_id=str(trip.id),
                       user_id=request.user.id,
                       error=str(exc))
            compute_fatigue_score(str(trip.id))

        log_event(logger, "trip_ended", trip_id=str(trip.id), user_id=request.user.id)

        return Response(TripSerializer(trip).data)


class TripHistoryView(APIView):
    def get(self, request):
        trips = Trip.objects.filter(user=request.user)
        return Response(TripSerializer(trips, many=True).data)
