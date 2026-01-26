from django.shortcuts import render
from datetime import datetime
from .models import Medicine, RoutineCheck

def medicine_dashboard(request):
    current_time = datetime.now().time()
    medicines = Medicine.objects.all()
    routine_checks = RoutineCheck.objects.all()

    due_medicines = [
        m for m in medicines
        if m.time.hour == current_time.hour
    ]

    low_stock = [
        m for m in medicines
        if m.quantity <= m.low_stock_alert
    ]

    return render(request, 'medicines.html', {
        'due_medicines': due_medicines,
        'routine_checks': routine_checks,
        'low_stock': low_stock
    })
