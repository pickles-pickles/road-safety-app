from django.urls import path

from .views import EndTripView, StartTripView, TripHistoryView

urlpatterns = [
    path("start", StartTripView.as_view(), name="trip-start"),
    path("end", EndTripView.as_view(), name="trip-end"),
    path("history", TripHistoryView.as_view(), name="trip-history"),
]
