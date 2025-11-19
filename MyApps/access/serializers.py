from rest_framework import serializers
from .models import Promotion, Ticket, TicketPromotion, Checkin
from MyApps.accounts.models import Customer
from MyApps.accounts.serializers import CustomerBasicSerializer
from MyApps.schedule.models import Show, Seat
from MyApps.schedule.serializers import ShowBasicSerializer, SeatBasicSerializer

class PromotionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Promotion
        fields = '__all__'


class PromotionBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Promotion
        fields = ("id", "name", "code", "discount_percentage", "start_date", "end_date")


class TicketSerializer(serializers.ModelSerializer):
    # Lectura
    customer = CustomerBasicSerializer(read_only=True)
    show = ShowBasicSerializer(read_only=True)
    seat = SeatBasicSerializer(read_only=True)
    promotions = PromotionBasicSerializer(many=True, read_only=True)

    # Escritura: solo ids
    customer_id = serializers.PrimaryKeyRelatedField(
        source='customer',
        queryset=Customer.objects.all(),
        write_only=True
    )
    show_id = serializers.PrimaryKeyRelatedField(
        source='show',
        queryset=Show.objects.all(),
        write_only=True
    )
    seat_id = serializers.PrimaryKeyRelatedField(
        source='seat',
        queryset=Seat.objects.all(),
        write_only=True
    )

    class Meta:
        model = Ticket
        fields = '__all__'


class TicketBasicSerializer(serializers.ModelSerializer):
    customer = CustomerBasicSerializer(read_only=True)
    show = ShowBasicSerializer(read_only=True)

    class Meta:
        model = Ticket
        fields = ("id", "ticket_code", "customer", "show", "ticket_status", "status")


class TicketPromotionSerializer(serializers.ModelSerializer):
    # Lectura
    ticket = TicketBasicSerializer(read_only=True)
    promotion = PromotionBasicSerializer(read_only=True)

    # Escritura
    ticket_id = serializers.PrimaryKeyRelatedField(
        source='ticket',
        queryset=Ticket.objects.all(),
        write_only=True
    )
    promotion_id = serializers.PrimaryKeyRelatedField(
        source='promotion',
        queryset=Promotion.objects.all(),
        write_only=True
    )

    class Meta:
        model = TicketPromotion
        fields = '__all__'


class CheckinSerializer(serializers.ModelSerializer):
    # Lectura
    ticket = TicketBasicSerializer(read_only=True)

    # Escritura
    ticket_id = serializers.PrimaryKeyRelatedField(
        source='ticket',
        queryset=Ticket.objects.all(),
        write_only=True
    )

    class Meta:
        model = Checkin
        fields = '__all__'
