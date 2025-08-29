from django.urls import path

from classes.views import (
    FitnessClassListCreateView, FitnessClassDetailView,
    BookingListCreateView, BookingDetailView
)

app_name = 'classes'

urlpatterns = [
    path('classes/', FitnessClassListCreateView.as_view(), name='class-list-create'),
    path('classes/<int:pk>/', FitnessClassDetailView.as_view(), name='class-detail'),
    path('bookings/', BookingListCreateView.as_view(), name='booking-list-create'),
    path('bookings/<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),
]
