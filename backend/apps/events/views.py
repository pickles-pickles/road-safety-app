import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.analytics.logging import log_event
from apps.analytics.metrics import GPS_ACCURACY_LOSS_TOTAL, HARD_BRAKE_EVENTS_TOTAL
from apps.trips.models import Trip

from .models import DrivingEvent
from .serializers import DrivingEventSerializer, TelemetryEventSerializer

logger = logging.getLogger(__name__)


class TelemetryIngestView(APIView):
    def post(self, request):
        serializer = TelemetryEventSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        trip_id = serializer.validated_data["trip_id"]
        if not Trip.objects.filter(id=trip_id, user=request.user).exists():
            return Response({"detail": "Trip not found"}, status=status.HTTP_404_NOT_FOUND)

        event = serializer.save()
        log_event(
            logger,
            "telemetry_ingested",
            trip_id=str(event.trip_id),
            speed=event.speed_kmh,
            sample_timestamp=event.timestamp.isoformat(),
        )
        return Response(status=status.HTTP_201_CREATED)


class DrivingEventIngestView(APIView):
    def post(self, request):
        serializer = DrivingEventSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        trip_id = serializer.validated_data["trip_id"]
        if not Trip.objects.filter(id=trip_id, user=request.user).exists():
            return Response({"detail": "Trip not found"}, status=status.HTTP_404_NOT_FOUND)

        event = serializer.save()

        if event.type == DrivingEvent.EventType.HARD_BRAKE:
            HARD_BRAKE_EVENTS_TOTAL.inc()
        if event.type == DrivingEvent.EventType.GPS_ACCURACY_LOSS:
            GPS_ACCURACY_LOSS_TOTAL.inc()

        log_event(
            logger,
            event.type,
            trip_id=str(event.trip_id),
            value=event.value,
            speed=event.speed_kmh,
            sample_timestamp=event.timestamp.isoformat(),
        )
        return Response(status=status.HTTP_201_CREATED)
