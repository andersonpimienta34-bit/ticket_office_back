from rest_framework.routers import DefaultRouter
from .views_viewset import (
    PromotionViewSet,
    TicketViewSet,
    TicketPromotionViewSet,
    CheckinViewSet,
)

router = DefaultRouter()
router.register(r'promotions', PromotionViewSet)
router.register(r'tickets', TicketViewSet)
router.register(r'ticket-promotions', TicketPromotionViewSet)
router.register(r'checkins', CheckinViewSet)

urlpatterns = router.urls
