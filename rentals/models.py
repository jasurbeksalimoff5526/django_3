from django.db import models
from cars.models import Cars

class Rental(models.Model):
    customer_name = models.CharField(max_length=35)
    phone = models.CharField(max_length=20)
    car = models.ForeignKey(Cars, on_delete=models.CASCADE)
    pickup_location = models.CharField(max_length=200)
    dropoff_location = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return f"{self.customer_name} {self.car}"
