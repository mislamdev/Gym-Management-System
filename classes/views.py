from rest_framework import generics, permissions

from classes.models import FitnessClass, Booking
from classes.serializers import FitnessClassSerializer, BookingSerializer


class FitnessClassListCreateView(generics.ListCreateAPIView):
    queryset = FitnessClass.objects.all()
    serializer_class = FitnessClassSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class FitnessClassDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = FitnessClass.objects.all()
    serializer_class = FitnessClassSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class BookingListCreateView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(member=self.request.user)


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_update(self, serializer):
        serializer.save(member=self.request.user)
