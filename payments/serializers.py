from rest_framework import serializers

from payments.models import Payment
from users.serializers import UserSerializer


class PaymentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Payment
        fields = ['id', 'user', 'amount', 'payment_date']
        read_only_fields = ['id', 'user', 'payment_date']
