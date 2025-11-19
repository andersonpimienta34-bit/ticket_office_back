from django.db import models
from MyApps.setup.models import Event, Venue


STATUS_CHOICES = [
    ("active", "Active"),
    ("inactive", "Inactive"),
]

SHOW_STATUS_CHOICES = [
    ("scheduled", "Scheduled"),
    ("ongoing", "Ongoing"),
    ("finished", "Finished"),
    ("cancelled", "Cancelled"),
]


class Show(models.Model):
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="shows",
    )
    venue = models.ForeignKey(
        Venue,
        on_delete=models.CASCADE,
        related_name="shows",
    )
    show_datetime = models.DateTimeField()
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=15,
        choices=SHOW_STATUS_CHOICES,
        default="scheduled",
    )

    class Meta:
        verbose_name = "show"
        verbose_name_plural = "shows"

    def __str__(self):
        return f"{self.event.name} - {self.show_datetime}"


SEAT_STATUS_CHOICES = [
    ("available", "Available"),
    ("reserved", "Reserved"),
    ("sold", "Sold"),
    ("blocked", "Blocked"),
]


class Seat(models.Model):
    show = models.ForeignKey(
        Show,
        on_delete=models.CASCADE,
        related_name="seats",
    )
    row = models.CharField(max_length=10)
    number = models.CharField(max_length=10)
    seat_type = models.CharField(max_length=50, blank=True, null=True)
    base_price_modifier = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        help_text="Price modifier added to show base price.",
    )
    seat_status = models.CharField(
        max_length=10,
        choices=SEAT_STATUS_CHOICES,
        default="available",
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "seat"
        verbose_name_plural = "seats"
        unique_together = ("show", "row", "number")

    def __str__(self):
        return f"{self.row}-{self.number} ({self.show})"
