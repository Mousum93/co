from django.db import models


# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=50)
    
class Category(models.Model):
    price=models.IntegerField()
    quan=models.IntegerField()
    name=models.CharField(max_length=50)
    product = models.ForeignKey(Product,on_delete=models.CASCADE,null=True)
    image = models.ImageField(upload_to='image',null=True)

