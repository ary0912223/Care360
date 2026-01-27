from django.shortcuts import render
from datetime import datetime
from .models import Medicine, RoutineCheck

def medicine_dashboard(request):
    current_time = datetime.now().time().replace(second=0, microsecond=0)

    medicines = Medicine.objects.all()
    routine_checks = RoutineCheck.objects.all()

def medicine_dashboard(request):
    return render(request, 'medicine_dashboard.html')

def medicine_list(request):
    medicines = Medicine.objects.all()
    return render(request, 'medicine_list.html', {'medicines': medicines})

def medicine_reminder(request):
    return render(request, 'Care360_medi.html')

    due_medicines = [
        m for m in medicines
       if m.reminder_time.hour == current_time.hour
        and m.reminder_time.minute == current_time.minute
    ]

    low_stock = [
        m for m in medicines
        if m.total_tablets <= m.low_stock_limit
    ]

    return render(request, 'medicines.html', {
        'due_medicines': due_medicines,
        'routine_checks': routine_checks,
        'low_stock': low_stock,
        'medicines': medicines
    })
