from rest_framework import serializers
from .models import Show, Seat
from MyApps.setup.models import Event, Venue
from MyApps.setup.serializers import EventBasicSerializer, VenueBasicSerializer


class ShowSerializer(serializers.ModelSerializer):
    # Lectura
    event = EventBasicSerializer(read_only=True)
    venue = VenueBasicSerializer(read_only=True)

    # Escritura
    event_id = serializers.PrimaryKeyRelatedField(
        source='event',
        queryset=Event.objects.all(),
        write_only=True
    )
    venue_id = serializers.PrimaryKeyRelatedField(
        source='venue',
        queryset=Venue.objects.all(),
        write_only=True
    )

    class Meta:
        model = Show
        fields = '__all__'


class ShowBasicSerializer(serializers.ModelSerializer):
    event = EventBasicSerializer(read_only=True)
    venue = VenueBasicSerializer(read_only=True)

    class Meta:
        model = Show
        fields = ("id", "event", "venue", "show_datetime", "status")


class SeatSerializer(serializers.ModelSerializer):
    # Lectura
    show = ShowBasicSerializer(read_only=True)

    # Escritura
    show_id = serializers.PrimaryKeyRelatedField(
        source='show',
        queryset=Show.objects.all(),
        write_only=True
    )

    class Meta:
        model = Seat
        fields = '__all__'


class SeatBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = ("id", "row", "number", "seat_type", "seat_status")
