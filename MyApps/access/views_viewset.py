from rest_framework import viewsets
from .models import Promotion, Ticket, TicketPromotion, Checkin
from .serializers import (
    PromotionSerializer,
    TicketSerializer,
    TicketPromotionSerializer,
    CheckinSerializer,
)


class PromotionViewSet(viewsets.ModelViewSet):
    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer


class TicketPromotionViewSet(viewsets.ModelViewSet):
    queryset = TicketPromotion.objects.all()
    serializer_class = TicketPromotionSerializer


class CheckinViewSet(viewsets.ModelViewSet):
    queryset = Checkin.objects.all()
    serializer_class = CheckinSerializer
