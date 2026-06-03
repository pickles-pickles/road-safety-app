from rest_framework import serializers

from .models import FatigueScore


class FatigueScoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = FatigueScore
        fields = ("score", "factors", "computed_at")
