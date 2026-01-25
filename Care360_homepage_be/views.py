from django.shortcuts import render

def home(request):
    return render(request, "Care360.html")