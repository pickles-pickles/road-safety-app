from django.urls import path

from .views import DrivingEventIngestView, TelemetryIngestView

urlpatterns = [
    path("telemetry", TelemetryIngestView.as_view(), name="telemetry-ingest"),
    path("driving", DrivingEventIngestView.as_view(), name="driving-event-ingest"),
]
