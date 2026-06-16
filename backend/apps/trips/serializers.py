from rest_framework import serializers

from .models import Trip


class TripSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trip
        fields = ("id", "started_at", "ended_at", "status")

class EndTripRequestSerializer(serializers.Serializer):
    trip_id = serializers.UUIDField()
