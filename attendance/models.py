from django.db import models

from classes.models import FitnessClass
from users.models import User


class Attendance(models.Model):
    member = models.ForeignKey(User, on_delete=models.CASCADE)
    fitness_class = models.ForeignKey(FitnessClass, on_delete=models.CASCADE)
    date = models.DateField()
    is_present = models.BooleanField(default=False)

    def __str__(self):
        return f"Attendance for {self.member.username} in {self.fitness_class.name}"
