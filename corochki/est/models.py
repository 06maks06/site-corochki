from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    fio = models.CharField('ФИО', max_length=100)
    phone = models.CharField('Телефон', max_length=17)

class Application(models.Model):
    COURSE_CHOICES = [
        ('основы алгоритмизации и программирования', 'Основы алгоритмизации и программирования'),
        ('основы веб-дизайна', 'Основы веб-дизайна'),
        ('основы проектирования баз данных', 'Основы проектирования баз данных')
    ]
    PAYMENT_CHOICES = [
        ('наличными', 'Наличными'),
        ('переводом по номеру телефона', 'Переводом по номеру телефона')
    ]
    STATUS_CHOICES = [
        ('Новая', 'Новая'),
        ('Идет обучение', 'Идет обучение'),
        ('Обучение завершено', 'Обучение завершено'),
        ('Отменена', 'Отменена')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    unique_id = models.IntegerField(unique=True)
    list = models.CharField(max_length=100, choices=COURSE_CHOICES)
    date = models.DateTimeField()
    list2 = models.CharField(max_length=100, choices=PAYMENT_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Новая')
    feedback = models.CharField(max_length=300, blank=True, null=True)

    def __str__(self):
        return f"Заявка #{self.unique_id} - {self.user.username}"