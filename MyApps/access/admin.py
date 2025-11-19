from django.contrib import admin
from .models import Promotion, Ticket, TicketPromotion, Checkin


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "code", "discount_percentage", "start_date", "end_date", "status")
    search_fields = ("name", "code")
    list_filter = ("status", "start_date", "end_date")
    list_editable = ("status",)
    ordering = ("start_date",)

    fieldsets = (
        ("Promotion information", {
            "fields": ("name", "code", "description", "discount_percentage", "status")
        }),
        ("Dates", {
            "fields": ("start_date", "end_date"),
        }),
    )


class TicketPromotionInline(admin.TabularInline):
    model = TicketPromotion
    extra = 1
    fields = ("promotion", "applied_amount", "status")
    autocomplete_fields = ["promotion"]

    def get_extra(self, request, obj=None, **kwargs):
        return 2 if obj is None else 1


class CheckinInline(admin.StackedInline):
    model = Checkin
    extra = 0
    fields = ("checkin_datetime", "gate", "checkin_status", "status")


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "ticket_code",
        "customer",
        "show",
        "seat",
        "price",
        "purchase_datetime",
        "ticket_status",
        "status",
    )
    search_fields = (
        "ticket_code",
        "customer__first_name",
        "customer__last_name",
        "customer__document_id",
        "show__event__name",
        "show__venue__name",
        "seat__row",
        "seat__number",
    )
    list_filter = ("ticket_status", "status", "purchase_datetime")
    list_editable = ("ticket_status", "status")
    ordering = ("-purchase_datetime",)
    date_hierarchy = "purchase_datetime"

    autocomplete_fields = ["customer", "show", "seat"]
    readonly_fields = ("purchase_datetime",)

    inlines = [TicketPromotionInline, CheckinInline]

    fieldsets = (
        ("Ticket information", {
            "fields": ("ticket_code", "customer", "show", "seat", "price", "ticket_status", "status")
        }),
        ("Dates", {
            "fields": ("purchase_datetime",),
        }),
    )


@admin.register(TicketPromotion)
class TicketPromotionAdmin(admin.ModelAdmin):
    list_display = ("id", "ticket", "promotion", "applied_amount", "status")
    search_fields = (
        "ticket__ticket_code",
        "promotion__name",
        "promotion__code",
    )
    list_filter = ("status",)
    list_editable = ("status",)
    autocomplete_fields = ["ticket", "promotion"]
    ordering = ("ticket",)


@admin.register(Checkin)
class CheckinAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "ticket",
        "checkin_datetime",
        "gate",
        "checkin_status",
        "status",
    )
    search_fields = (
        "ticket__ticket_code",
        "ticket__customer__first_name",
        "ticket__customer__last_name",
    )
    list_filter = ("checkin_status", "status", "checkin_datetime")
    list_editable = ("checkin_status", "status")
    ordering = ("-checkin_datetime",)
    date_hierarchy = "checkin_datetime"

    autocomplete_fields = ["ticket"]
