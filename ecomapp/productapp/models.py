from django.db import models

# Create your models here.
class productmodel(models.Model):
    pid = models.AutoField(primary_key=True)
    pname = models.CharField(max_length=100)
    ptype = models.CharField(max_length=100)
    pprice = models.CharField(max_length=100)
    pquantity = models.CharField(max_length=100)

class cart(models.Model):
    cartid = models.AutoField(primary_key=True)
    productid = models.IntegerField()
    pprice = models.FloatField(max_length=100)