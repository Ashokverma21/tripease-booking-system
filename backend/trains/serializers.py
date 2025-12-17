from rest_framework import serializers
from .models import Train, TrainSchedule, Coach, TrainBooking


# ================= COACH =================
class CoachSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coach
        fields = [
            "id",
            "coach_type",
            "total_seats",
            "available_seats",
            "price",
        ]


# ================= TRAIN =================
class TrainSerializer(serializers.ModelSerializer):
    class Meta:
        model = Train
        fields = [
            "id",
            "train_number",
            "train_name",
        ]


# ================= TRAIN SCHEDULE (SEARCH PAGE) =================
class TrainScheduleSerializer(serializers.ModelSerializer):
    train = TrainSerializer(read_only=True)
    coaches = CoachSerializer(many=True, read_only=True)

    class Meta:
        model = TrainSchedule
        fields = [
            "id",
            "train",
            "source",
            "destination",
            "departure_date",
            "departure_time",
            "arrival_time",
            "coaches",
        ]


# ================= TRAIN BOOKING (MY BOOKINGS PAGE) =================
class TrainBookingSerializer(serializers.ModelSerializer):
    booking_type = serializers.SerializerMethodField()
    train = serializers.SerializerMethodField()
    source = serializers.SerializerMethodField()
    destination = serializers.SerializerMethodField()
    coach = CoachSerializer(read_only=True)

    class Meta:
        model = TrainBooking
        fields = [
            "id",
            "booking_type",
            "train",
            "source",
            "destination",
            "coach",
            "seats_booked",
            "amount_paid",
            "status",
            "created_at",
        ]

    def get_booking_type(self, obj):
        return "train"

    def get_train(self, obj):
        return {
            "id": obj.schedule.train.id,
            "train_number": obj.schedule.train.train_number,
            "train_name": obj.schedule.train.train_name,
        }

    def get_source(self, obj):
        return obj.schedule.source

    def get_destination(self, obj):
        return obj.schedule.destination
