from django.db import models

# Create your models here.

class employee(models.Model):
    emp_name = models.CharField(max_length=255, null=True)
    emp_email = models.EmailField(null=True)
    emp_phone = models.CharField(max_length=255, null=True)
    emp_department = models.CharField(max_length=255, null=True)


class Product(models.Model):
    product_name = models.CharField(max_length=255, null=True)
    product_price = models.IntegerField(null=True)
    product_quantity = models.IntegerField(null=True)
    product_image = models.ImageField(upload_to="image/", null=True)
