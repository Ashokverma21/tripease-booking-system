from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db import transaction

from .models import TrainSchedule, TrainBooking, Coach
from .serializers import TrainScheduleSerializer


# ================= TRAIN SEARCH =================
class TrainSearchView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        source = request.GET.get("source")
        destination = request.GET.get("destination")
        date = request.GET.get("date")

        schedules = TrainSchedule.objects.all()

        if source:
            schedules = schedules.filter(source__iexact=source)

        if destination:
            schedules = schedules.filter(destination__iexact=destination)

        if date:
            schedules = schedules.filter(departure_date=date)

        serializer = TrainScheduleSerializer(schedules, many=True)
        return Response(serializer.data)


# ================= TRAIN BOOKING CREATE =================
class TrainBookingCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        schedule_id = request.data.get("schedule_id")
        coach_id = request.data.get("coach_id")
        seats = int(request.data.get("seats", 1))

        coach = get_object_or_404(Coach, id=coach_id)

        if coach.available_seats < seats:
            return Response(
                {"error": "Not enough seats"},
                status=status.HTTP_400_BAD_REQUEST
            )

        amount = coach.price * seats

        with transaction.atomic():
            booking = TrainBooking.objects.create(
                user=request.user,
                schedule_id=schedule_id,
                coach_id=coach_id,
                seats_booked=seats,
                amount_paid=amount,
                status="PENDING"
            )

            coach.available_seats -= seats
            coach.save()

        return Response(
            {
                "id": booking.id,
                "amount_paid": booking.amount_paid
            },
            status=status.HTTP_201_CREATED
        )


# ================= TRAIN BOOKING CANCEL =================
class CancelTrainBookingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        booking = get_object_or_404(
            TrainBooking,
            id=pk,
            user=request.user
        )

        if booking.status != "CONFIRMED":
            return Response(
                {"error": "Only confirmed bookings can be cancelled"},
                status=status.HTTP_400_BAD_REQUEST
            )

        with transaction.atomic():
            # seat rollback
            coach = booking.coach
            coach.available_seats += booking.seats_booked
            coach.save()

            booking.status = "CANCELLED"
            booking.save()

        return Response(
            {"message": "Train booking cancelled successfully"},
            status=status.HTTP_200_OK
        )
