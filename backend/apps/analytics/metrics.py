from prometheus_client import Counter, Gauge, Histogram

TRIP_STARTED_TOTAL = Counter("trip_started_total", "Total number of trips started")
TRIP_DURATION_SECONDS = Histogram("trip_duration_seconds", "Observed trip duration in seconds")
HARD_BRAKE_EVENTS_TOTAL = Counter("hard_brake_events_total", "Total hard brake events")
GPS_ACCURACY_LOSS_TOTAL = Counter("gps_accuracy_loss_total", "Total GPS accuracy loss events")
FATIGUE_SCORE_AVG = Gauge("fatigue_score_avg", "Latest average fatigue score")
