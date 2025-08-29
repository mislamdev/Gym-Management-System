from rest_framework import serializers


class MembershipReportSerializer(serializers.Serializer):
    plan__name = serializers.CharField()
    user_count = serializers.IntegerField()


class AttendanceReportSerializer(serializers.Serializer):
    class_name = serializers.CharField(source='class')
    attendance_rate = serializers.FloatField()
    total_sessions = serializers.IntegerField()
    present_count = serializers.IntegerField()


class PaymentReportSerializer(serializers.Serializer):
    total_revenue = serializers.DecimalField(max_digits=10, decimal_places=2)
