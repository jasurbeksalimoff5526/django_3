from django.urls import path
from . import views
from .views import add_cars

urlpatterns = [
    path("", views.all_cars),
    path('add/', add_cars, name='add'),


]