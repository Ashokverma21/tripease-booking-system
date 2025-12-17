from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction

from .models import Booking
from flights.models import Flight
from .serializers import BookingSerializer

from trains.models import TrainBooking
from trains.serializers import TrainBookingSerializer


class CreateBookingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            flight_id = request.data.get("flight_id")
            seats = int(request.data.get("seats", 1))

            if not flight_id:
                return Response(
                    {"error": "Flight ID required"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            flight = Flight.objects.get(id=flight_id)

            if flight.available_seats < seats:
                return Response(
                    {"error": "Not enough seats"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            amount = flight.price * seats

            with transaction.atomic():
                booking = Booking.objects.create(
                    user=request.user,
                    flight=flight,
                    seats_booked=seats,
                    amount_paid=amount,
                    status="PENDING"
                )

                flight.available_seats -= seats
                flight.save()

            serializer = BookingSerializer(booking)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        except Flight.DoesNotExist:
            return Response(
                {"error": "Flight not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        except Exception as e:
            print("BOOKING ERROR:", e)
            return Response(
                {"error": "Booking failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class UserBookingListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        flights = Booking.objects.filter(user=request.user)
        trains = TrainBooking.objects.filter(user=request.user)

        flight_data = BookingSerializer(flights, many=True).data
        train_data = TrainBookingSerializer(trains, many=True).data

        return Response(flight_data + train_data)


class CancelBookingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, booking_id):
        try:
            booking = Booking.objects.get(id=booking_id, user=request.user)
        except Booking.DoesNotExist:
            return Response(
                {"error": "Booking not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        if booking.status == "CANCELLED":
            return Response(
                {"error": "Booking already cancelled"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        booking.status = "CANCELLED"
        booking.save()

        return Response(
            {"message": "Booking cancelled successfully"},
            status=status.HTTP_200_OK,
        )
