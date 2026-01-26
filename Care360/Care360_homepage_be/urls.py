from django.urls import path
from .views import home, games, medicines
# from Care360.Care360_homepage_be import views

urlpatterns = [
    path("", home, name="home"),
    path('/games', games, name='games'),
    path('/medicines', medicines, name='medicines')

]
