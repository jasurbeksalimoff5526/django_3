from django.db import models

class Cars(models.Model):
    CATEGORY_CHOICES = [
        ("Sedan", "sedan"),
        ("Hatchback", "hatchback"),
        ("Coupe", "coupe"),
        ("Minivan", "minivan"),
        ("SUV/Crossover", "suv/crossover"),
    ]

    COLOR_CHOICES = [
        ("qora", "Qora"),
        ("oq", "Oq"),
        ("kulrang", "Kulrang"),
        ("kumush", "Kumush"),
        ("ko‘k", "Ko‘k"),
        ("qizil", "Qizil"),
        ("yashil", "Yashil"),
        ("sariq", "Sariq"),
        ("to‘q sariq", "To‘q sariq"),
        ("jigarrang", "Jigarrang"),
    ]



    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    color = models.CharField(choices=COLOR_CHOICES)
    price_per_day = models.DecimalField(max_digits=20, decimal_places=2)
    available = models.BooleanField(default=True)
    images = models.ImageField(upload_to="cars/image/")


    def __str__(self):
        return f"{self.brand} {self.model}"

