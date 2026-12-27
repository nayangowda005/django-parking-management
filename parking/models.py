from django.db import models


class ParkingSlot(models.Model):
    floor_num = models.IntegerField()
    slot_num = models.IntegerField()
    vehicle_no = models.CharField(max_length=20, null=True, blank=True)
    start_time = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = ("floor_num", "slot_num")
        ordering = ["floor_num", "slot_num"]

    @property
    def is_occupied(self) -> bool:
        return self.vehicle_no is not None

    def __str__(self):
        status = f"Occupied ({self.vehicle_no})" if self.is_occupied else "Available"
        return f"Floor {self.floor_num} - Slot {self.slot_num}: {status}"
