from django.db import models

class Flight(models.Model):
    airline = models.CharField(max_length=100)
    flight_number = models.CharField(max_length=20)

    source = models.CharField(max_length=50)
    destination = models.CharField(max_length=50)

    departure_date = models.DateField()   # 👈 DATE FIELD
    departure_time = models.TimeField()
    arrival_time = models.TimeField()

    price = models.DecimalField(max_digits=10, decimal_places=2)
    total_seats = models.IntegerField()
    available_seats = models.IntegerField()

    def __str__(self):
        return f"{self.airline} {self.flight_number}"
