from rest_framework.routers import DefaultRouter
from .views_viewset import CustomerViewSet, PaymentViewSet

router = DefaultRouter()
router.register(r'customers', CustomerViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = router.urls
