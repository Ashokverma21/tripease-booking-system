from django.db import models
from django.conf import settings


# =====================
# TRAIN
# =====================
class Train(models.Model):
    train_number = models.CharField(max_length=20)
    train_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.train_number} - {self.train_name}"


# =====================
# TRAIN SCHEDULE
# =====================
class TrainSchedule(models.Model):
    train = models.ForeignKey(
        Train,
        on_delete=models.CASCADE,
        related_name="schedules"
    )
    source = models.CharField(max_length=50)
    destination = models.CharField(max_length=50)

    departure_date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()

    def __str__(self):
        return f"{self.train} | {self.source} → {self.destination} ({self.departure_date})"


# =====================
# COACH
# =====================
class Coach(models.Model):
    COACH_TYPES = (
        ("SL", "Sleeper"),
        ("3A", "AC 3 Tier"),
        ("2A", "AC 2 Tier"),
        ("1A", "First AC"),
        ("CC", "Chair Car"),
    )

    schedule = models.ForeignKey(
        TrainSchedule,
        on_delete=models.CASCADE,
        related_name="coaches"
    )

    coach_type = models.CharField(max_length=2, choices=COACH_TYPES)
    total_seats = models.IntegerField()
    available_seats = models.IntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.schedule} | {self.coach_type}"


# =====================
# TRAIN BOOKING
# =====================
class TrainBooking(models.Model):
    STATUS_CHOICES = (
        ("PENDING", "Pending"),
        ("CONFIRMED", "Confirmed"),
        ("CANCELLED", "Cancelled"),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="train_bookings"
    )

    schedule = models.ForeignKey(
        TrainSchedule,
        on_delete=models.CASCADE
    )

    coach = models.ForeignKey(
        Coach,
        on_delete=models.CASCADE
    )

    seats_booked = models.IntegerField()
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} | {self.schedule} | {self.coach.coach_type}"
