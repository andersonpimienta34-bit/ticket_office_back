from rest_framework import serializers
from .models import Customer, Payment


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'


class CustomerBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ("id", "first_name", "last_name", "document_id", "email")


class PaymentSerializer(serializers.ModelSerializer):
    # Lectura
    customer = CustomerBasicSerializer(read_only=True)

    # Escritura
    customer_id = serializers.PrimaryKeyRelatedField(
        source='customer',
        queryset=Customer.objects.all(),
        write_only=True
    )

    class Meta:
        model = Payment
        fields = '__all__'
