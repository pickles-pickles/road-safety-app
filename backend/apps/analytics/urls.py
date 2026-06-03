from django.urls import path

from .views import TripSummaryView, UserSafetyScoreView

urlpatterns = [
    path("trips/<uuid:trip_id>/summary", TripSummaryView.as_view(), name="trip-summary"),
    path("user/safety-score", UserSafetyScoreView.as_view(), name="user-safety-score"),
]
