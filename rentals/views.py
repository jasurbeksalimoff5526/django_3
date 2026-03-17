from django.shortcuts import render, redirect
from .models import Rental
from cars.models import Cars

def get_rental(request):
    rental = Rental.objects.all()
    return render(request, 'rental.html', context={"rental":rental})

def rental_create(request, car_id):
    car = Cars.objects.get(id=car_id)

    if request.method == "POST":
        Rental.objects.create(
            customer_name=request.POST.get("customer_name"),
            phone=request.POST.get("phone"),
            car=car,
            pickup_location=request.POST.get("pickup_location"),
            dropoff_location=request.POST.get("dropoff_location"),
            start_date=request.POST.get("start_date"),
            end_date=request.POST.get("end_date"),
        )
        return redirect("rental_success")  # keyin shu url qilamiz

    return render(request, "create.html", {"car": car})

def rental_success(request):
    return render(request, "success.html")