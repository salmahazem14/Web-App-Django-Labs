from django.urls import path
from .views import search_items

urlpatterns = [
    path('items/', search_items),
]