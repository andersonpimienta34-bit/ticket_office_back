from django.contrib import admin
from .models import Customer, Payment


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "document_id", "email", "phone", "status")
    search_fields = ("first_name", "last_name", "document_id", "email", "phone")
    list_filter = ("status",)
    list_editable = ("status",)
    ordering = ("first_name", "last_name")

    fieldsets = (
        ("Customer information", {
            "fields": ("first_name", "last_name", "document_id", "status")
        }),
        ("Contact", {
            "fields": ("email", "phone"),
        }),
    )


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "amount",
        "payment_datetime",
        "method",
        "payment_status",
        "status",
    )
    search_fields = (
        "customer__first_name",
        "customer__last_name",
        "customer__document_id",
        "reference_code",
    )
    list_filter = ("payment_status", "status", "method", "payment_datetime")
    list_editable = ("payment_status", "status")
    ordering = ("-payment_datetime",)
    date_hierarchy = "payment_datetime"

    autocomplete_fields = ["customer"]
    readonly_fields = ("payment_datetime",)

    fieldsets = (
        ("Payment information", {
            "fields": ("customer", "amount", "method", "payment_status", "status")
        }),
        ("Details", {
            "fields": ("reference_code", "payment_datetime"),
        }),
    )
