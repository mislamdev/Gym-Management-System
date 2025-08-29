from rest_framework.routers import DefaultRouter

from memberships.views import MembershipPlanViewSet, SubscriptionViewSet

app_name = 'memberships'

router = DefaultRouter()
router.register(r'plans', MembershipPlanViewSet, basename='membership-plan')
router.register(r'subscriptions', SubscriptionViewSet, basename='subscription')

urlpatterns = router.urls
