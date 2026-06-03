import uuid

from django.db import models

from apps.trips.models import Trip


class TelemetryEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name="telemetry_events")
    timestamp = models.DateTimeField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    speed_kmh = models.FloatField()
    accuracy_meters = models.FloatField(null=True, blank=True)
    acceleration_ms2 = models.FloatField(null=True, blank=True)
    gyro_z = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class DrivingEvent(models.Model):
    class EventType(models.TextChoices):
        HARD_BRAKE = "hard_brake", "Hard brake"
        SHARP_TURN = "sharp_turn", "Sharp turn"
        RAPID_ACCELERATION = "rapid_acceleration", "Rapid acceleration"
        GPS_ACCURACY_LOSS = "gps_accuracy_loss", "GPS accuracy loss"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name="driving_events")
    type = models.CharField(max_length=32, choices=EventType.choices)
    timestamp = models.DateTimeField()
    value = models.FloatField()
    speed_kmh = models.FloatField(null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
