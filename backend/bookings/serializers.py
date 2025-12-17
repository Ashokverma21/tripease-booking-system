from rest_framework import serializers
from .models import Booking
from flights.serializers import FlightSerializer


class BookingSerializer(serializers.ModelSerializer):
    flight = FlightSerializer(read_only=True)
    booking_type = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = "__all__"

    def get_booking_type(self, obj):
        return "flight"
