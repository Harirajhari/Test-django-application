from rest_framework import viewsets
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from .models import Item
from .serializers import ItemSerializer
from .forms import ItemForm


# ── DRF API (existing) ────────────────────────────────────────────────────────
class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


# ── Template Views ────────────────────────────────────────────────────────────
class ItemListView(ListView):
    model = Item
    template_name = "items/item_list.html"
    context_object_name = "items"


class ItemDetailView(DetailView):
    model = Item
    template_name = "items/item_detail.html"
    context_object_name = "item"


class ItemCreateView(SuccessMessageMixin, CreateView):
    model = Item
    form_class = ItemForm
    template_name = "items/item_form.html"
    success_url = reverse_lazy("item-list")
    success_message = "Item created successfully!"


class ItemUpdateView(SuccessMessageMixin, UpdateView):
    model = Item
    form_class = ItemForm
    template_name = "items/item_form.html"
    success_url = reverse_lazy("item-list")
    success_message = "Item updated successfully!"


class ItemDeleteView(SuccessMessageMixin, DeleteView):
    model = Item
    template_name = "items/item_confirm_delete.html"
    success_url = reverse_lazy("item-list")
    success_message = "Item deleted."
