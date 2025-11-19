from rest_framework.routers import DefaultRouter
from .views_viewset import ShowViewSet, SeatViewSet

router = DefaultRouter()
router.register(r'shows', ShowViewSet)
router.register(r'seats', SeatViewSet)

urlpatterns = router.urls
