from django.urls import path
from .views import medicine_dashboard

urlpatterns = [
    path('', medicine_dashboard, name='medicines'),
]
