from rest_framework import serializers

from memberships.models import MembershipPlan, Subscription
from users.serializers import UserSerializer


class MembershipPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = MembershipPlan
        fields = ['id', 'name', 'price', 'duration_days']


class SubscriptionSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    plan = MembershipPlanSerializer(read_only=True)
    plan_id = serializers.PrimaryKeyRelatedField(queryset=MembershipPlan.objects.all(), source='plan', write_only=True)

    class Meta:
        model = Subscription
        fields = ['id', 'user', 'plan', 'plan_id', 'start_date', 'end_date']
        read_only_fields = ['id', 'user', 'plan', 'start_date', 'end_date']
