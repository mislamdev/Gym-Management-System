from rest_framework.views import APIView
from django.db.models import Count, Sum
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema

from attendance.models import Attendance
from classes.models import FitnessClass
from memberships.models import Subscription
from payments.models import Payment
from .models import MembershipReportSerializer, AttendanceReportSerializer, PaymentReportSerializer


@extend_schema(responses=MembershipReportSerializer(many=True))
class MembershipReportView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        data = (
            Subscription.objects.values('plan__name')
            .annotate(user_count=Count('user'))
            .order_by('plan__name')
        )
        return Response(list(data))


@extend_schema(responses=AttendanceReportSerializer(many=True))
class AttendanceReportView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        classes = FitnessClass.objects.all()
        report = []
        for fitness_class in classes:
            total = Attendance.objects.filter(fitness_class=fitness_class).count()
            present = Attendance.objects.filter(fitness_class=fitness_class, is_present=True).count()
            rate = (present / total) * 100 if total > 0 else 0
            report.append({
                'class': fitness_class.name,
                'attendance_rate': rate,
                'total_sessions': total,
                'present_count': present
            })
        # Rename 'class' to 'class_name' for serializer compatibility
        for r in report:
            r['class_name'] = r.pop('class')
        return Response(report)


@extend_schema(responses=PaymentReportSerializer)
class PaymentReportView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        total_revenue = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
        return Response({'total_revenue': total_revenue})
