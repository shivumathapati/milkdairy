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
    bank_account = models.CharField(max_length=50, blank=True, null=True)
    aadhar_number = models.CharField(max_length=20, blank=True, null=True)
    mobile = models.CharField(max_length=15, blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    join_date = models.DateField(auto_now_add=True, null=True)

    def __str__(self):
        return self.name






from django.db import models

class milktest(models.Model):

    date = models.DateField()
    farmerid = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    session = models.CharField(max_length=10)
    milk_type = models.CharField(max_length=20, default='Cow')

    milkqty = models.FloatField()
    fat = models.FloatField()
    snf = models.FloatField(null=True, blank=True)
    rate = models.FloatField()
    total = models.FloatField()
    is_edited = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.date} - {self.farmerid} - {self.name}"

class MilkRateSetting(models.Model):
    MILK_TYPES = (
        ('Cow', 'Cow'),
        ('Buffalo', 'Buffalo'),
    )
    milk_type = models.CharField(max_length=20, choices=MILK_TYPES, unique=True)
    
    # FAT Boundaries
    min_fat = models.FloatField(help_text="Minimum acceptable FAT % (e.g., 3.0 for Cow)", default=3.0)
    max_fat = models.FloatField(help_text="Maximum acceptable FAT % (e.g., 5.5 for Cow)", default=5.5)
    
    # Rate Boundaries
    min_rate = models.FloatField(help_text="Minimum rate per Ltr", default=20.0)
    max_rate = models.FloatField(help_text="Maximum rate per Ltr", default=50.0)
    
    # Multiplier rate
    fat_multiplier = models.FloatField(default=7.0)
    snf_multiplier = models.FloatField(default=3.0, null=True, blank=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.milk_type} Settings (FAT: {self.min_fat}-{self.max_fat})"

class AdvanceLoan(models.Model):
    date = models.DateField(auto_now_add=True)
    farmer_id = models.CharField(max_length=20)
    amount = models.FloatField()
    reason = models.CharField(max_length=255, blank=True, null=True)
    is_deducted = models.BooleanField(default=False)
    deducted_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.farmer_id} - ₹{self.amount} - Deducted: {self.is_deducted}"