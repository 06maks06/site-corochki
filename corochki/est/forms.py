from dataclasses import fields
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import User, Application

class UserRegistrationForm(forms.ModelForm):
    username = forms.CharField(
        min_length=6,
        max_length=100,
        label='Логин',
        widget=forms.TextInput(attrs={'placeholder': 'Введите логин'})
    )
    password = forms.CharField(
        min_length=8,
        max_length=100,
        label='Пароль',
        widget=forms.PasswordInput(attrs={'placeholder': 'Введите пароль'})
    )
    email = forms.CharField(
        max_length=100,
        label='Электронная почта',
        widget=forms.EmailInput(attrs={'placeholder': 'Введите почту'})
    )
    class Meta:
        model = User
        fields = ['username', 'fio', 'phone', 'email', 'password']
        widgets = {
            'fio': forms.TextInput(attrs={'placeholder': 'Введите ФИО'}),
            'phone': forms.TextInput(attrs={'placeholder': '8(XXX)XXX-XX-XX'})
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


class UserLoginForm(AuthenticationForm):
    username = forms.CharField(
        max_length=100,
        label='Логин',
        widget=forms.TextInput(attrs={'placeholder': 'Введите логин'})
    )
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={'placeholder': 'Введите пароль'})
    )


class CreateApplication(forms.ModelForm):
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
    adres = forms.CharField(max_length=200, label='Адрес', widget=forms.TextInput(attrs={'placeholder': 'Введите адрес доставки товара'}))
    email = forms.CharField(max_length=200, label='Почта', widget=forms.TextInput(attrs={'placeholder': 'Введите адрес электронной почты'}))
    date = forms.DateTimeField(label='Дата и время', widget=forms.TextInput(attrs={'placeholder': 'Введите дату и время услуги'}))
    list = forms.ChoiceField(label="Тип уборки", choices=CLEANING_CHOICES)
    list2 = forms.ChoiceField(label="Способ оплаты", choices=PAYMENT_CHOICES)

    class Meta:
        model = Application
        fields = ['adres', 'email', 'date', 'list', 'list2']