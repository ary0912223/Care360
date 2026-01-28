from django.shortcuts import render

def home(request):
    return render(request, "Care360.html")

def games(request):
    return render(request, 'care360_games.html')
def medicines(request):
    return render(request, 'Care360_medi.html')
def sudoku(request):
    return render(request, "sudoku.html")
def rps(request):
    return render(request, "rps.html")
def guessthenum(request):
    return render(request, "guessthenum.html")
def tictaktoe(request):
    return render(request, "tictaktoe.html")
>>>>>>> c08ccf5a01b81fb5c0e1fa6688a9c1ae373e48bf
