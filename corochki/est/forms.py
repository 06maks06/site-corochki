from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, Application

class UserRegistrationForm(UserCreationForm):
    username = forms.CharField(max_length=100, label='Логин', widget=forms.TextInput(attrs={'placeholder': 'Введите логин'}))
    fio = forms.CharField(max_length=100, label='ФИО', widget=forms.TextInput(attrs={'placeholder': 'Введите ФИО'}))
    phone = forms.CharField(max_length=17, label='Телефон', widget=forms.TextInput(attrs={'placeholder': 'Введите номер телефона'}))
    email = forms.EmailField(max_length=100, label='Адрес', widget=forms.EmailInput(attrs={'placeholder': 'Введите адрес электронной почты'}))
    password1 = forms.CharField(min_length=6, max_length=100, label='Пароль', widget=forms.PasswordInput(attrs={'placeholder': 'Введите пароль'}))
    password2 = forms.CharField(min_length=6, max_length=100, label='Повторите пароль', widget=forms.PasswordInput(attrs={'placeholder': 'Повторите пароль'}))

    class Meta:
        model = User
        fields = ['username', 'fio', 'phone', 'email', 'password1', 'password2']

class UserLoginForm(AuthenticationForm):
    username = forms.CharField(max_length=100, label='Логин', widget=forms.TextInput(attrs={'placeholder': 'Введите логин'}))
    password = forms.CharField(min_length=6, max_length=100, label='Пароль', widget=forms.PasswordInput(attrs={'placeholder': 'Введите пароль'}))

    class Meta:
        model = User
        fields = ['username', 'password']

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
