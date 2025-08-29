from django.urls import path

from reports.views import MembershipReportView, AttendanceReportView, PaymentReportView

app_name = 'reports'

urlpatterns = [
    path('membership/', MembershipReportView.as_view(), name='membership-report'),
    path('attendance/', AttendanceReportView.as_view(), name='attendance-report'),
    path('payment/', PaymentReportView.as_view(), name='payment-report'),
]
