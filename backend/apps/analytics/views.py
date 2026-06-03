from django.db.models import Avg
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.events.models import DrivingEvent, TelemetryEvent
from apps.trips.models import Trip

from .models import FatigueScore
from .serializers import FatigueScoreSerializer


class TripSummaryView(APIView):
    def get(self, request, trip_id):
        trip = Trip.objects.get(id=trip_id, user=request.user)
        fatigue_score = getattr(trip, "fatigue_score", None)
        return Response(
            {
                "trip_id": str(trip.id),
                "started_at": trip.started_at,
                "ended_at": trip.ended_at,
                "driving_events": DrivingEvent.objects.filter(trip=trip).count(),
                "telemetry_events": TelemetryEvent.objects.filter(trip=trip).count(),
                "fatigue_score": FatigueScoreSerializer(fatigue_score).data if fatigue_score else None,
            }
        )


class UserSafetyScoreView(APIView):
    def get(self, request):
        trip_ids = Trip.objects.filter(user=request.user).values_list("id", flat=True)
        average = FatigueScore.objects.filter(trip_id__in=trip_ids).aggregate(avg=Avg("score"))["avg"]
        return Response({"safety_score": max(0, 100 - int(average or 0))})
