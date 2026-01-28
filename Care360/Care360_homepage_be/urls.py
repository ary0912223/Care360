from django.urls import path, include
from .views import home, games
# from Care360.Care360_homepage_be import views

urlpatterns = [
    path("", home, name="home"),
    path('games', games, name='games'),
    path('medicines/', include('medicines.urls')),
]
