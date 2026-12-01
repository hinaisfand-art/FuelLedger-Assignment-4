from decimal import Decimal, ROUND_HALF_UP

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import F, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import FuelForm, SaleForm
from .models import Fuel, Sale


@login_required
def dashboard(request):
    today = Sale.objects.filter(created_at__date=timezone.localdate())
    return render(request, "station/dashboard.html", {
        "revenue": today.aggregate(total=Sum("total", default=0))["total"],
        "sale_count": today.count(),
        "low_stock": Fuel.objects.filter(stock__lte=F("reorder_level")).count(),
        "sales": Sale.objects.select_related("fuel")[:5],
    })


@login_required
def inventory(request):
    search = request.GET.get("q", "").strip()
    fuels = Fuel.objects.filter(name__icontains=search)
    return render(request, "station/inventory.html", {"fuels": fuels, "search": search})


@login_required
def fuel_form(request, pk=None):
    fuel = get_object_or_404(Fuel, pk=pk) if pk is not None else None
    form = FuelForm(request.POST if request.method == "POST" else None, instance=fuel)
    if request.method == "POST" and form.is_valid():
        if fuel is None:
            form.save()
        elif form.changed_data:
            # A price-only edit should not overwrite a concurrent stock deduction.
            form.instance.save(update_fields=form.changed_data)
        messages.success(request, "Fuel inventory saved.")
        return redirect("station:inventory")
    return render(request, "station/form.html", {
        "form": form, "title": "Edit fuel" if fuel else "Add fuel",
        "cancel_route": "station:inventory",
    })


@login_required
def sales(request):
    return render(request, "station/sales.html", {
        "sales": Sale.objects.select_related("fuel"),
    })


@login_required
def record_sale(request):
    form = SaleForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        sale = form.save(commit=False)
        with transaction.atomic():
            # Check and deduct stock in the same SQL statement.
            updated = Fuel.objects.filter(pk=sale.fuel_id, stock__gte=sale.litres).update(
                stock=F("stock") - sale.litres
            )
            if updated:
                sale.unit_price = Fuel.objects.get(pk=sale.fuel_id).price
                sale.total = (sale.litres * sale.unit_price).quantize(
                    Decimal("0.01"), rounding=ROUND_HALF_UP
                )
                sale.save()
        if updated:
            messages.success(request, f"Sale #{sale.pk} recorded.")
            return redirect("station:sales")
        form.add_error("litres", "There is not enough stock to record this sale.")
    return render(request, "station/form.html", {
        "form": form, "title": "Record sale", "cancel_route": "station:sales",
    })
