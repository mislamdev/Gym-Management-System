from rest_framework import serializers

from attendance.models import Attendance
from classes.models import FitnessClass
from users.serializers import UserSerializer


class FitnessClassSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = FitnessClass
        fields = ['id', 'name']


class AttendanceSerializer(serializers.ModelSerializer):
    member = UserSerializer(read_only=True)
    fitness_class = FitnessClassSimpleSerializer(read_only=True)
    fitness_class_id = serializers.PrimaryKeyRelatedField(queryset=FitnessClass.objects.all(), source='fitness_class',
                                                          write_only=True)

    class Meta:
        model = Attendance
        fields = ['id', 'member', 'fitness_class', 'fitness_class_id', 'date', 'is_present']
        read_only_fields = ['id', 'member', 'fitness_class', 'date']
