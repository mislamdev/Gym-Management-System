from django.urls import path

from payments.views import PaymentListCreateView, PaymentDetailView

app_name = 'payments'

urlpatterns = [
    path('payments/', PaymentListCreateView.as_view(), name='payment-list-create'),
    path('payments/<int:pk>/', PaymentDetailView.as_view(), name='payment-detail'),
]
