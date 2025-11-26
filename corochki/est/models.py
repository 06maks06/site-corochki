from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    fio = models.CharField('ФИО', max_length=100)
    phone = models.CharField('Телефон', max_length=17)

class Application(models.Model):
    PAYMENT_CHOICES = [
        ('наличными', 'Наличными'),
        ('переводом по номеру телефона', 'Переводом по номеру телефона')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    unique_id = models.IntegerField(unique=True)
    name = models.CharField(max_length=150, null=False)
    date = models.DateTimeField()
    list = models.CharField(max_length=100, choices=PAYMENT_CHOICES)
    status = models.CharField(max_length=20, default='Новая')

    def __str__(self):
        return f"Заявка #{self.unique_id} - {self.user.username}"