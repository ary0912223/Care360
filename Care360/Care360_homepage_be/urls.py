
from django.urls import path

from .views import home, games, medicines, sudoku, rps, guessthenum, tictaktoe
# from Care360.Care360_homepage_be import views
# from Care360.Care360_homepage_be import views

urlpatterns = [
    path("", home, name="home"),
    path("games", games, name='games'),
    path("medicines", medicines, name='medicines'),
    path("sudoku", sudoku, name="sudoku"),
    path("rps", rps, name="rps"),
    path("guessthenum", guessthenum, name="guessthenum"),
    path("tictaktoe", tictaktoe, name="tictaktoe"),


]
