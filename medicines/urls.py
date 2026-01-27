from django.urls import path
from .views import medicine_dashboard, medicine_list, medicine_reminder

urlpatterns = [
    path('', medicine_dashboard, name='medicine_dashboard'),
    path('list/', medicine_list, name='medicine_list'),
    path('reminder/', medicine_reminder, name='medicine_reminder'),
]
