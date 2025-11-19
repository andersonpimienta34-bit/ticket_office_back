from django.contrib import admin
from .models import Category, Venue, Event


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "status")
    search_fields = ("name",)
    list_filter = ("status",)
    list_editable = ("status",)
    ordering = ("name",)

    fieldsets = (
        ("Category information", {
            "fields": ("name", "description", "status")
        }),
    )


@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "city", "capacity", "status")
    search_fields = ("name", "city", "address")
    list_filter = ("status", "city")
    list_editable = ("status",)
    ordering = ("name",)

    fieldsets = (
        ("Venue information", {
            "fields": ("name", "address", "city", "capacity", "status")
        }),
    )


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "venue", "start_date", "end_date", "status")
    search_fields = ("name", "category__name", "venue__name")
    list_filter = ("status", "category", "venue", "start_date")
    list_editable = ("status",)
    ordering = ("start_date",)

    autocomplete_fields = ["category", "venue"]

    fieldsets = (
        ("Event information", {
            "fields": ("name", "description", "category", "venue", "status")
        }),
        ("Dates", {
            "fields": ("start_date", "end_date"),
        }),
    )
