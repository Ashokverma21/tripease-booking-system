from django.urls import path
from .views import TrainSearchView,TrainBookingCreateView,CancelTrainBookingView

urlpatterns = [
    path("search/", TrainSearchView.as_view(), name="train-search"),
    path("trains-bookings/create/", TrainBookingCreateView.as_view()),
    path("cancel/<int:pk>/", CancelTrainBookingView.as_view()),
]
