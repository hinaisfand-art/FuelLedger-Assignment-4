from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models

MIN_LITRES = Decimal("0.01")


class Fuel(models.Model):
    name = models.CharField(max_length=60, unique=True)
    price = models.DecimalField("price per litre (PKR)", max_digits=9, decimal_places=2,
                                validators=[MinValueValidator(MIN_LITRES)])
    stock = models.DecimalField("stock (litres)", max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(Decimal("0"))])
    reorder_level = models.DecimalField("low-stock threshold (litres)", max_digits=10,
                                        decimal_places=2, default=100,
                                        validators=[MinValueValidator(Decimal("0"))])

    class Meta:
        ordering = ["name"]
        constraints = [
            models.CheckConstraint(condition=models.Q(price__gt=0, stock__gte=0, reorder_level__gte=0),
                                   name="valid_fuel_amounts"),
        ]

    def __str__(self):
        return self.name

    @property
    def is_low(self):
        return self.stock <= self.reorder_level


class Sale(models.Model):
    fuel = models.ForeignKey(Fuel, on_delete=models.PROTECT, related_name="sales")
    litres = models.DecimalField(max_digits=10, decimal_places=2,
                                 validators=[MinValueValidator(MIN_LITRES)])
    unit_price = models.DecimalField(max_digits=9, decimal_places=2)
    total = models.DecimalField(max_digits=19, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]
