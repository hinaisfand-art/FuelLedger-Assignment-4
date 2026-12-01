from django import forms

from .models import Fuel, Sale


class FuelForm(forms.ModelForm):
    class Meta:
        model = Fuel
        fields = ["name", "price", "stock", "reorder_level"]


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ["fuel", "litres"]
