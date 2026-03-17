from django.urls import path
from . import views

urlpatterns = [
    path("", views.get_rental),
    path('rent/<int:car_id>/', views.rental_create, name='rental_create'),
    path('success/', views.rental_success, name='rental_success'),

]
