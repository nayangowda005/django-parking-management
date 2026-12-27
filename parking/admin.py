from django.contrib import admin
from .models import ParkingSlot


@admin.register(ParkingSlot)
class ParkingSlotAdmin(admin.ModelAdmin):
    list_display = ("floor_num", "slot_num", "vehicle_no", "start_time", "is_occupied")
    list_filter = ("floor_num",)
