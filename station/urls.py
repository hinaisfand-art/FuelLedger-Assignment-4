from django.urls import path

from . import views

app_name = "station"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("inventory/", views.inventory, name="inventory"),
    path("inventory/add/", views.fuel_form, name="fuel_add"),
    path("inventory/<int:pk>/edit/", views.fuel_form, name="fuel_edit"),
    path("sales/", views.sales, name="sales"),
    path("sales/new/", views.record_sale, name="record_sale"),
]
