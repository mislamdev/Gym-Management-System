from django.urls import path
from .views import AttendanceListCreateView, AttendanceDetailView

app_name = 'attendance'

urlpatterns = [
    path('records/', AttendanceListCreateView.as_view(), name='attendance-list-create'),
    path('records/<int:pk>/', AttendanceDetailView.as_view(), name='attendance-detail'),
]

