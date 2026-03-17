from django.shortcuts import render
from .models import Cars

def all_cars(request):
    cars = Cars.objects.all()
    return render(request, 'cars.html', context={"cars":cars})

