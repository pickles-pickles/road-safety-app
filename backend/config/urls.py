from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("apps.accounts.urls")),
    path("api/trips/", include("apps.trips.urls")),
    path("api/events/", include("apps.events.urls")),
    path("api/", include("apps.analytics.urls")),
    path("", include("django_prometheus.urls")),
        path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path ( 'docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui') , 
    path ( 'redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc' ) ,
]
