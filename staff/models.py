from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
from django.db import models



# Create your models here.









class userlogin(models.Model):

    username = models.CharField(max_length=40)
    password = models.CharField(max_length=40)
    utype = models.CharField(max_length=20)

    def __str__(self):
        return self.username


class payment(models.Model):
    paymentid= models.CharField(max_length=40)
    farmerid = models.CharField(max_length=40)
    centerid = models.CharField(max_length=30)
    collectionid = models.CharField(max_length=40)
    totalamount = models.CharField(max_length=40)
    peridstart = models.CharField(max_length=40)
    peridend = models.CharField(max_length=50)
    paymentdate = models.CharField(max_length=30)











from django.db import models

class registration(models.Model):

    email = models.CharField(max_length=40)
    password = models.CharField(max_length=40)
    utype = models.CharField(max_length=20)

    def __str__(self):
        return self.email


from django.db import models

class Farmer(models.Model):
    farmer_id = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=100)
    village = models.CharField(max_length=100)

    def __str__(self):
        return self.name






from django.db import models

class milktest(models.Model):

    date = models.DateField()
    farmerid = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    session = models.CharField(max_length=10)

    milkqty = models.FloatField()
    fat = models.FloatField()
    snf = models.FloatField()
    rate = models.FloatField()
    total = models.FloatField()

    def __str__(self):
        return f"{self.date} - {self.farmerid} - {self.name}"