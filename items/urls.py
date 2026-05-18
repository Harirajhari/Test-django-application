from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import (
    ItemViewSet,
    ItemListView, ItemDetailView,
    ItemCreateView, ItemUpdateView, ItemDeleteView,
)

# API routes
router = DefaultRouter()
router.register(r'items', ItemViewSet)

# Template routes
urlpatterns = [
    path("",          ItemListView.as_view(),   name="item-list"),
    path("<int:pk>/", ItemDetailView.as_view(), name="item-detail"),
    path("new/",      ItemCreateView.as_view(), name="item-create"),
    path("<int:pk>/edit/",   ItemUpdateView.as_view(), name="item-update"),
    path("<int:pk>/delete/", ItemDeleteView.as_view(), name="item-delete"),
] + router.urls
