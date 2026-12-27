from rest_framework import serializers


class ParkRequestSerializer(serializers.Serializer):
    floor_num = serializers.IntegerField(min_value=1)
    slot_num = serializers.IntegerField(min_value=1)
    vehicle_no = serializers.CharField(max_length=20)
    start_time = serializers.IntegerField(min_value=0, max_value=23)


class CheckoutRequestSerializer(serializers.Serializer):
    floor_num = serializers.IntegerField(min_value=1)
    slot_num = serializers.IntegerField(min_value=1)
    vehicle_no = serializers.CharField(max_length=20)
    end_time = serializers.IntegerField(min_value=0, max_value=23)
