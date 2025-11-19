from rest_framework.routers import DefaultRouter
from .views_viewset import CategoryViewSet, VenueViewSet, EventViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'venues', VenueViewSet)
router.register(r'events', EventViewSet)

urlpatterns = router.urls
