from django.db import models
from MyApps.schedule.models import Show, Seat
from MyApps.accounts.models import Customer


STATUS_CHOICES = [
    ("active", "Active"),
    ("inactive", "Inactive"),
]


class Promotion(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)
    discount_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="Percentage discount applied to ticket price.",
    )
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "promotion"
        verbose_name_plural = "promotions"

    def __str__(self):
        return f"{self.name} ({self.code})"


TICKET_STATUS_CHOICES = [
    ("reserved", "Reserved"),
    ("paid", "Paid"),
    ("cancelled", "Cancelled"),
    ("used", "Used"),
]


class Ticket(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="tickets",
    )
    show = models.ForeignKey(
        Show,
        on_delete=models.CASCADE,
        related_name="tickets",
    )
    seat = models.OneToOneField(
        Seat,
        on_delete=models.PROTECT,
        related_name="ticket",
    )
    ticket_code = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_datetime = models.DateTimeField(auto_now_add=True)
    ticket_status = models.CharField(
        max_length=10,
        choices=TICKET_STATUS_CHOICES,
        default="reserved",
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    # Many-to-many with Promotion through TicketPromotion
    promotions = models.ManyToManyField(
        Promotion,
        through="TicketPromotion",
        related_name="tickets",
        blank=True,
    )

    class Meta:
        verbose_name = "ticket"
        verbose_name_plural = "tickets"

    def __str__(self):
        return f"Ticket {self.ticket_code}"


class TicketPromotion(models.Model):
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name="ticket_promotions",
    )
    promotion = models.ForeignKey(
        Promotion,
        on_delete=models.CASCADE,
        related_name="ticket_promotions",
    )
    applied_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Discount amount applied to this ticket.",
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "ticket promotion"
        verbose_name_plural = "ticket promotions"

    def __str__(self):
        return f"{self.promotion.code} on {self.ticket.ticket_code}"


CHECKIN_STATUS_CHOICES = [
    ("pending", "Pending"),
    ("checked_in", "Checked in"),
    ("rejected", "Rejected"),
]


class Checkin(models.Model):
    ticket = models.OneToOneField(
        Ticket,
        on_delete=models.CASCADE,
        related_name="checkin",
    )
    checkin_datetime = models.DateTimeField(blank=True, null=True)
    gate = models.CharField(max_length=50, blank=True, null=True)
    checkin_status = models.CharField(
        max_length=15,
        choices=CHECKIN_STATUS_CHOICES,
        default="pending",
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")

    class Meta:
        verbose_name = "checkin"
        verbose_name_plural = "checkins"

    def __str__(self):
        return f"Checkin for {self.ticket.ticket_code}"
