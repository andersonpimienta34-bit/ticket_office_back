from django.contrib import admin
from .models import Show, Seat


class SeatInline(admin.TabularInline):
    model = Seat
    extra = 1
    fields = ("row", "number", "seat_type", "base_price_modifier", "seat_status", "status")

    def get_extra(self, request, obj=None, **kwargs):
        return 5 if obj is None else 1


@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    list_display = ("id", "event", "venue", "show_datetime", "base_price", "status")
    search_fields = (
        "event__name",
        "venue__name",
    )
    list_filter = ("status", "show_datetime", "venue", "event")
    list_editable = ("status",)
    ordering = ("-show_datetime",)
    date_hierarchy = "show_datetime"

    autocomplete_fields = ["event", "venue"]
    inlines = [SeatInline]

    fieldsets = (
        ("Show information", {
            "fields": ("event", "venue", "show_datetime", "base_price", "status")
        }),
    )


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "show",
        "row",
        "number",
        "seat_type",
        "base_price_modifier",
        "seat_status",
        "status",
    )
    search_fields = (
        "show__event__name",
        "show__venue__name",
        "row",
        "number",
    )
    list_filter = ("seat_status", "status", "seat_type")
    list_editable = ("seat_status", "status")
    ordering = ("show", "row", "number")

    autocomplete_fields = ["show"]
