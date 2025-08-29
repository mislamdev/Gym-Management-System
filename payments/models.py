from django.db import models

from users.models import User


class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)

    # This can be linked to a Subscription or a specific Class booking in the future

    def __str__(self):
        return f"Payment of ${self.amount} by {self.user.username}"
