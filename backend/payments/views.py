from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Payment
from bookings.models import Booking
from trains.models import TrainBooking


class CreatePaymentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        booking_id = request.data.get("booking_id")
        booking_type = request.data.get("booking_type")
        amount = request.data.get("amount")
        payment_id = request.data.get("razorpay_payment_id")

        if not booking_id or not amount or not booking_type:
            return Response(
                {"error": "Invalid payment data"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ✈️ FLIGHT PAYMENT
        if booking_type == "flight":
            booking = Booking.objects.get(
                id=booking_id,
                user=request.user
            )

            Payment.objects.create(
                user=request.user,
                flight_booking=booking,   # ✅ FIXED
                amount=amount,
                razorpay_payment_id=payment_id,
                status="SUCCESS"
            )

        # 🚆 TRAIN PAYMENT
        elif booking_type == "train":
            booking = TrainBooking.objects.get(
                id=booking_id,
                user=request.user
            )

            Payment.objects.create(
                user=request.user,
                train_booking=booking,
                amount=amount,
                razorpay_payment_id=payment_id,
                status="SUCCESS"
            )

        else:
            return Response(
                {"error": "Invalid booking type"},
                status=status.HTTP_400_BAD_REQUEST
            )

        booking.status = "CONFIRMED"
        booking.save()

        return Response(
            {"message": "Payment saved successfully"},
            status=status.HTTP_201_CREATED
        )
