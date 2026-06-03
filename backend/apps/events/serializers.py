from rest_framework import serializers

from .models import DrivingEvent, TelemetryEvent


class TelemetryEventSerializer(serializers.ModelSerializer):
    trip_id = serializers.UUIDField(write_only=True)

    class Meta:
        model = TelemetryEvent
        fields = (
            "trip_id",
            "timestamp",
            "latitude",
            "longitude",
            "speed_kmh",
            "accuracy_meters",
            "acceleration_ms2",
            "gyro_z",
        )

    def create(self, validated_data):
        validated_data["trip_id"] = validated_data.pop("trip_id")
        return super().create(validated_data)


class DrivingEventSerializer(serializers.ModelSerializer):
    trip_id = serializers.UUIDField(write_only=True)

    class Meta:
        model = DrivingEvent
        fields = ("trip_id", "type", "timestamp", "value", "speed_kmh", "metadata")

    def create(self, validated_data):
        validated_data["trip_id"] = validated_data.pop("trip_id")
        return super().create(validated_data)
