from django.urls import path, include

urlpatterns = [
    path('api/', include('items.urls')),  # REST API: /api/items/
    path('',     include('items.urls')),  # Templates: /  /new/  /<pk>/edit/ etc.
]
