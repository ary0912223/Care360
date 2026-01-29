from django.urls import path, include
from .views import home, games, rps, sudoku, guessthenum, tictactoe
# from Care360.Care360_homepage_be import views

urlpatterns = [
    path("", home, name="home"),
   path('games/', games, name='games'),
    path('medicines/', include('medicines.urls')),
    path('games/rps/', rps, name='rps'),
    path('games/sudoku/', sudoku, name='sudoku'),
    path('games/guess/', guessthenum, name='guessthenum'),
    path('games/tictactoe/', tictactoe, name='tictactoe'),
]
