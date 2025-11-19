from rest_framework import serializers
from .models import Category, Venue, Event


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class CategoryBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("id", "name")


class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = '__all__'


class VenueBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = ("id", "name", "city")


class EventSerializer(serializers.ModelSerializer):
    # Lectura: category y venue anidados
    category = CategoryBasicSerializer(read_only=True)
    venue = VenueBasicSerializer(read_only=True)

    # Escritura: solo ids
    category_id = serializers.PrimaryKeyRelatedField(
        source='category',
        queryset=Category.objects.all(),
        write_only=True
    )
    venue_id = serializers.PrimaryKeyRelatedField(
        source='venue',
        queryset=Venue.objects.all(),
        write_only=True
    )

    class Meta:
        model = Event
        fields = '__all__'


class EventBasicSerializer(serializers.ModelSerializer):
    category = CategoryBasicSerializer(read_only=True)
    venue = VenueBasicSerializer(read_only=True)

    class Meta:
        model = Event
        fields = ("id", "name", "category", "venue", "start_date", "end_date", "status")
