from django.urls import path
from .views import async_timer_view

urlpatterns = [
    path('timer/', async_timer_view),
]