import uuid

from django.db import models

from apps.trips.models import Trip


class FatigueScore(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    trip = models.OneToOneField(Trip, on_delete=models.CASCADE, related_name="fatigue_score")
    score = models.PositiveSmallIntegerField()
    factors = models.JSONField(default=list)
    computed_at = models.DateTimeField(auto_now=True)
