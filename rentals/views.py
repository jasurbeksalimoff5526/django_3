from django.shortcuts import render
from .models import Rental

def get_rental(request):
    rental = Rental.objects.all()
    return render(request, 'rental.html', context={"rental":rental})
