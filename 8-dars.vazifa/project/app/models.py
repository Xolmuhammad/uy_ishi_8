from django.db import models

class ServiceCategory(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Mechanic(models.Model):
    full_name = models.CharField(max_length=150)
    experience_year = models.IntegerField(default=0)
    phone = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name

class Service(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.IntegerField()
    is_available = models.BooleanField(default=True)
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE)
    mechanic = models.ForeignKey(Mechanic, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
