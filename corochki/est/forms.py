from dataclasses import fields
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.core.validators import RegexValidator
from .models import User, Application

class UserRegistrationForm(forms.ModelForm):
    username = forms.CharField(
        min_length=6,
        max_length=100,
        label='Логин',
        widget=forms.TextInput(attrs={'placeholder': 'Введите логин'}),
        validators=[RegexValidator(
            regex=r'^[a-zA-Z0-9]+$',
            message='Логин должен содержать только латинские буквы и цифры'
        )]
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
        widget=forms.EmailInput(attrs={'placeholder': 'Введите адрес электронной почты'})
    )

    fio = forms.CharField(
        max_length=100,
        label='ФИО',
        widget=forms.TextInput(attrs={'placeholder': 'Введите ФИО'}),
        validators=[RegexValidator(
            regex=r'^[а-яА-ЯёЁ\s]+$',
            message='ФИО должно содержать только кириллические символы и пробелы'
        )]
    )

    phone = forms.CharField(
        max_length=17,
        label='Телефон',
        widget=forms.TextInput(attrs={'placeholder': '8(XXX)XXX-XX-XX'}),
        validators=[RegexValidator(
            regex=r'^8\(\d{3}\)\d{3}-\d{2}-\d{2}$',
            message='Телефон должен быть в формате: 8(XXX)XXX-XX-XX'
        )]
    )

    class Meta:
        model = User
        fields = ['username', 'fio', 'phone', 'email', 'password']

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
    PAYMENT_CHOICES = [
        ('наличными', 'Наличными'),
        ('переводом по номеру телефона', 'Переводом по номеру телефона')
    ]
    name = forms.CharField(max_length=150, label='Название курса', widget=forms.TextInput(attrs={'placeholder': 'Введите наименование курса'}))
    date = forms.DateTimeField(label='Дата', widget=forms.TextInput(attrs={'placeholder': 'Введите дату начала обучения'}))
    list = forms.ChoiceField(label='Способ оплаты', choices=PAYMENT_CHOICES)

    class Meta:
        model = Application
        fields = ['name', 'date', 'list']