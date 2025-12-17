from django.urls import path
from .views import CreateBookingView, UserBookingListView, CancelBookingView
from trains.views import CancelTrainBookingView


urlpatterns = [
    
    path('create/', CreateBookingView.as_view()),
    path("", UserBookingListView.as_view()),
    path("cancel/<int:booking_id>/", CancelBookingView.as_view()),
    path("train/cancel/<int:pk>/", CancelTrainBookingView.as_view()),


]
