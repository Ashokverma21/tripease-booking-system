from django.db import models
from accounts.models import User
from bookings.models import Booking
from trains.models import TrainBooking


class Payment(models.Model):
    STATUS_CHOICES = (
        ("SUCCESS", "Success"),
        ("FAILED", "Failed"),
        ("PENDING", "Pending"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    flight_booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="payment"
    )

    train_booking = models.OneToOneField(
        TrainBooking,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="payment"
    )

    razorpay_payment_id = models.CharField(max_length=100, blank=True, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.status}"
