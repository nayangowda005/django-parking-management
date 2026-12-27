from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import ParkRequestSerializer, CheckoutRequestSerializer
from .services import ParkingService
from .pricing import HourlyPricing  # Swap to FlatPricing(50) here anytime!


def get_parking_service() -> ParkingService:
    service = ParkingService(pricing=HourlyPricing(rate_per_hr=20))
    # Automatically creates Floor 1 (10 slots) and Floor 2 (10 slots) on first load
    service.initialize_floors({1: 10, 2: 10})
    return service


def dashboard_view(request):
    """Serves the main HTML frontend page."""
    return render(request, "parking/index.html")


class DashboardAPIView(APIView):
    """GET /api/dashboard/ -> Returns live slot statuses for all floors."""

    def get(self, request):
        service = get_parking_service()
        return Response(service.get_dashboard_data(), status=status.HTTP_200_OK)


class ParkVehicleAPIView(APIView):
    """POST /api/park/ -> Parks a vehicle into an available slot."""

    def post(self, request):
        serializer = ParkRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = get_parking_service()
        try:
            receipt = service.park_vehicle(**serializer.validated_data)
            return Response(receipt, status=status.HTTP_200_OK)
        except ValueError as err:
            return Response({"error": str(err)}, status=status.HTTP_400_BAD_REQUEST)


class CheckoutVehicleAPIView(APIView):
    """POST /api/checkout/ -> Removes a vehicle and returns the fare receipt."""

    def post(self, request):
        serializer = CheckoutRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = get_parking_service()
        try:
            receipt = service.checkout_vehicle(**serializer.validated_data)
            return Response(receipt, status=status.HTTP_200_OK)
        except ValueError as err:
            return Response({"error": str(err)}, status=status.HTTP_400_BAD_REQUEST)
