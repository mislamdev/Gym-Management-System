from rest_framework import serializers

from classes.models import FitnessClass, Booking
from users.serializers import UserSerializer


class FitnessClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = FitnessClass
        fields = ['id', 'name', 'instructor', 'schedule', 'capacity']


class BookingSerializer(serializers.ModelSerializer):
    member = UserSerializer(read_only=True)
    fitness_class = FitnessClassSerializer(read_only=True)
    fitness_class_id = serializers.PrimaryKeyRelatedField(queryset=FitnessClass.objects.all(), source='fitness_class',
                                                          write_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'member', 'fitness_class', 'fitness_class_id', 'booking_date']
        read_only_fields = ['id', 'member', 'fitness_class', 'booking_date']
