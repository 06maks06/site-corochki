from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import Model

class User(AbstractUser):
    username = models.CharField(max_length=100, unique=True, null=False)
    password = models.CharField(max_length=100, unique=True, null=False)
    fio = models.CharField(max_length=100, unique=True, null=False)
    phone = models.CharField(max_length=17, unique=True, null=False)
    email = models.EmailField(max_length=100, unique=True, null=False)

class Application(Model):
    CLEANING_CHOICES = [
        ('общий клининг', 'Общий клининг'),
        ('генеральная уборка', 'Генеральная уборка'),
        ('послестроительная уборка', 'Послестроительная уборка'),
        ('химчистка ковров и мебели', 'Химчистка ковров и мебели')
    ]
    PAYMENT_CHOICES = [
        ('наличные', 'Наличные'),
        ('банковская карта', 'Банковская карта')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    unique_id = models.IntegerField(unique=True)
    adres = models.CharField(max_length=200, null=False)
    email = models.CharField(max_length=200, null=False)
    date = models.DateTimeField(max_length=10)
    list = models.CharField(max_length=100, choices=CLEANING_CHOICES, null=False)
    list2 = models.CharField(max_length=100, choices=PAYMENT_CHOICES, null=False)
    comm = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default='В работе')
