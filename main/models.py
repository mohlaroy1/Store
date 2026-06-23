from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    details = models.TextField(blank=True, null=True)
    amount = models.FloatField(blank=True, null=True)
    unit = models.CharField(max_length=20, blank=True, null=True)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name