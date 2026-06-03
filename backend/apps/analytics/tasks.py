from celery import shared_task
from django.db.models import Avg, Count
from django.utils import timezone

from apps.events.models import DrivingEvent, TelemetryEvent
from apps.trips.models import Trip

from .metrics import FATIGUE_SCORE_AVG
from .models import FatigueScore


@shared_task
def compute_fatigue_score(trip_id: str) -> int:
    trip = Trip.objects.get(id=trip_id)
    factors: list[dict[str, object]] = []
    score = 0

    ended_at = trip.ended_at or timezone.now()
    duration_minutes = (ended_at - trip.started_at).total_seconds() / 60
    if duration_minutes > 90:
        score += 35
        factors.append({"factor": "long_trip", "value": round(duration_minutes, 1)})

    if trip.started_at.hour < 5 or trip.started_at.hour >= 22:
        score += 25
        factors.append({"factor": "nighttime_driving", "value": trip.started_at.hour})

    event_counts = DrivingEvent.objects.filter(trip=trip).values("type").annotate(count=Count("id"))
    risky_event_total = sum(item["count"] for item in event_counts)
    if risky_event_total >= 5:
        score += 20
        factors.append({"factor": "frequent_risky_events", "value": risky_event_total})

    speed_stats = TelemetryEvent.objects.filter(trip=trip).aggregate(avg_speed=Avg("speed_kmh"))
    if speed_stats["avg_speed"] and risky_event_total >= 3:
        score += 10
        factors.append({"factor": "inconsistent_speed_pattern", "value": round(speed_stats["avg_speed"], 1)})

    score = min(score, 100)
    FatigueScore.objects.update_or_create(trip=trip, defaults={"score": score, "factors": factors})

    average = FatigueScore.objects.aggregate(avg=Avg("score"))["avg"] or 0
    FATIGUE_SCORE_AVG.set(average)
    return score
