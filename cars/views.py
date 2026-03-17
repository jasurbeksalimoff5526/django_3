from django.shortcuts import render, redirect
from .models import Cars

def all_cars(request):
    cars = Cars.objects.all()
    return render(request, 'cars.html', context={"cars":cars})

def add_cars(request):
    if request.method == "POST":
        brand = request.POST.get('brand')
        model = request.POST.get('model')
        category = request.POST.get('category')
        color = request.POST.get('color')
        price_per_day = request.POST.get('price_per_day')
        avilable = request.POST.get('avilable')
        images = request.POST.get('images')

        cars = Cars(brand=brand, model=model, category=category, color=color,
                    price_per_day=price_per_day, avilable=avilable, images=images)
        return redirect('list')

    return render(request, 'add_car.html')


