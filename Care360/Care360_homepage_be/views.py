from django.shortcuts import render

def home(request):
    return render(request, "Care360.html")

def games(request):
    return render(request, 'care360_games.html')
# def medicines(request):
#     return render(request, 'Care360_medi.html')
