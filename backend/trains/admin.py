from django.contrib import admin
from .models import Train, TrainSchedule, Coach, TrainBooking

admin.site.register(Train)
admin.site.register(TrainSchedule)
admin.site.register(Coach)
admin.site.register(TrainBooking)
