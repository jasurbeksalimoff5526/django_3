from django.urls import path
from django.shortcuts import render
from cars.models import Cars
from rentals.models import Rental
def home(request):
    cars_count = Cars.objects.count()
    rental_count = Rental.objects.count()

    return render(request, "home.html", {
        "cars_count": cars_count,
        "rental_count": rental_count,
    })
