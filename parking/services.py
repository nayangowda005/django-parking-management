from .models import ParkingSlot
from .pricing import PricingStrategy


class ParkingService:
    def __init__(self, pricing: PricingStrategy):
        self.pricing = pricing  # Loosely coupled dependency injection

    def initialize_floors(self, floors_config: dict[int, int]) -> None:
        """Creates slots for each floor if they don't already exist (e.g., {1: 10, 2: 10})."""
        for floor_num, total_slots in floors_config.items():
            for slot_num in range(1, total_slots + 1):
                ParkingSlot.objects.get_or_create(
                    floor_num=floor_num, slot_num=slot_num
                )

    def get_dashboard_data(self) -> dict:
        slots = ParkingSlot.objects.all()
        floors = {}
        available_count = 0
        occupied_count = 0

        for slot in slots:
            floors.setdefault(slot.floor_num, []).append(
                {
                    "floor_num": slot.floor_num,
                    "slot_num": slot.slot_num,
                    "is_occupied": slot.is_occupied,
                    "vehicle_no": slot.vehicle_no,
                    "start_time": slot.start_time,
                }
            )
            if slot.is_occupied:
                occupied_count += 1
            else:
                available_count += 1

        return {
            "total_slots": available_count + occupied_count,
            "available_count": available_count,
            "occupied_count": occupied_count,
            "floors": floors,
        }

    def park_vehicle(
        self, floor_num: int, slot_num: int, vehicle_no: str, start_time: int
    ) -> dict:
        try:
            slot = ParkingSlot.objects.get(floor_num=floor_num, slot_num=slot_num)
        except ParkingSlot.DoesNotExist:
            raise ValueError(f"Slot {slot_num} on Floor {floor_num} does not exist.")

        if slot.is_occupied:
            raise ValueError(
                f"Slot {slot_num} on Floor {floor_num} is already occupied."
            )

        slot.vehicle_no = vehicle_no.upper()
        slot.start_time = start_time
        slot.save()

        return {
            "status": "parked",
            "floor_num": floor_num,
            "slot_num": slot_num,
            "vehicle_no": slot.vehicle_no,
            "start_time": start_time,
        }

    def checkout_vehicle(
        self, floor_num: int, slot_num: int, vehicle_no: str, end_time: int
    ) -> dict:
        try:
            slot = ParkingSlot.objects.get(floor_num=floor_num, slot_num=slot_num)
        except ParkingSlot.DoesNotExist:
            raise ValueError(f"Slot {slot_num} on Floor {floor_num} does not exist.")

        if not slot.is_occupied:
            raise ValueError(f"Slot {slot_num} is already empty.")
        if slot.vehicle_no != vehicle_no.upper():
            raise ValueError(f"Vehicle {vehicle_no} is not parked in Slot {slot_num}.")

        fare = self.pricing.calculate(slot.start_time, end_time)
        duration = max(1, end_time - slot.start_time)
        start_time = slot.start_time

        slot.vehicle_no = None
        slot.start_time = None
        slot.save()

        return {
            "status": "checked_out",
            "floor_num": floor_num,
            "slot_num": slot_num,
            "vehicle_no": vehicle_no.upper(),
            "start_time": start_time,
            "end_time": end_time,
            "duration_hrs": duration,
            "total_fare": fare,
        }
