from django.db import models

# Create your models here.
class Product(models.Model):
    id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    number_of_items = models.IntegerField()
    image = models.ImageField(upload_to='products/')
    category = models.CharField(max_length=50)
    color = models.CharField(max_length=30)
    size = models.CharField(max_length=10)
    star=models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

    def __str__(self):
        return self.name