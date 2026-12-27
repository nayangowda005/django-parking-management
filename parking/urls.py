from django.urls import path
from .views import (
    dashboard_view,
    DashboardAPIView,
    ParkVehicleAPIView,
    CheckoutVehicleAPIView,
)

urlpatterns = [
    # Frontend HTML page
    path("", dashboard_view, name="dashboard"),
    # Backend REST API endpoints
    path("api/dashboard/", DashboardAPIView.as_view(), name="api-dashboard"),
    path("api/park/", ParkVehicleAPIView.as_view(), name="api-park"),
    path("api/checkout/", CheckoutVehicleAPIView.as_view(), name="api-checkout"),
]
