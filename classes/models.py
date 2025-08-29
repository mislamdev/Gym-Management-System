from django.db import models

from users.models import User


class FitnessClass(models.Model):
    name = models.CharField(max_length=100)  # e.g., Yoga, Zumba
    instructor = models.CharField(max_length=100)
    schedule = models.DateTimeField()
    capacity = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Booking(models.Model):
    member = models.ForeignKey(User, on_delete=models.CASCADE)
    fitness_class = models.ForeignKey(FitnessClass, on_delete=models.CASCADE)
    booking_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('member', 'fitness_class')  # A member can only book a class once
