from django.urls import include, path
from .views import home, games
# from Care360.Care360_homepage_be import views

urlpatterns = [
    path("", home, name="home"),
    path('games', games, name='games'),
    path('medicines', include('medicines.urls')),
     path('medicines/', include('medicines.urls')),

]
