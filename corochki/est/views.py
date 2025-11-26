from django.contrib.auth import logout
from django.contrib.auth import login as auth_login
from django.db.transaction import commit
from django.shortcuts import render, redirect
from .forms import UserRegistrationForm, UserLoginForm, CreateApplication
from django.contrib import messages, auth
import random
from .models import Application

def index(request):
    if request.user.is_superuser:
        return redirect('admin_panel')
    if request.user.is_authenticated:
        applications = Application.objects.filter(user=request.user)
        return render(request, 'est/index.html', {'user': request.user, 'applications': applications})
    else:
        return render(request, 'est/index.html')

def application(request):
    if request.user.is_superuser:
        return redirect('admin_panel')
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = CreateApplication(request.POST)
            if form.is_valid():
                applications = form.save(commit=False)
                applications.user = request.user
                applications.unique_id = random.randint(1500, 9999)
                application.status = 'Новая'
                applications.save()
                messages.success(request, "Заявка на курс успешно создана!")
                return redirect('index')
        else:
            form = CreateApplication()
        return render(request, 'est/application.html', {'user': request.user, 'form': form})
    else:
        return redirect('index')

def register(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, "Вы успешно зарегистрированы!")
            return redirect('index')
    else:
        form = UserRegistrationForm()
    return render(request, 'est/register.html', {'form': form})

def login(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            username = request.POST['username']
            password = request.POST['password']
            user = auth.authenticate(username=username, password=password)
            if user:
                auth.login(request, user)
                return redirect('index')
    else:
        form = UserLoginForm()
    return render(request, 'est/auth.html', {'form': form})

def view_applications(request):
    views_applications = Application.objects.none()
    if request.user.is_authenticated:
        if request.user.is_superuser:
            views_applications = Application.objects.all()
        else:
            views_applications = Application.objects.filter(user=request.user)
    return render(request, 'est/view_applications.html', {'views_applications': views_applications})

def logout_view(request):
    logout(request)
    return redirect('index')

def admin_panel(request):
    if request.user.is_superuser:
        applications = Application.objects.all()
        return render(request, 'est/admin_panel.html', {'applications': applications})
    else:
        return redirect('index')

def deny(request):
    if request.method == 'POST':
        application_id = request.POST.get('id')
        application = Application.objects.get(id=application_id)
        application.status = 'Отклонено'
        application.save()
        return redirect('admin_panel')
    return redirect('admin_panel')

def accept(request):
    if request.method == 'POST':
        application_id = request.POST.get('id')
        application = Application.objects.get(id=application_id)
        application.status = 'Принято'
        application.save()
        return redirect('admin_panel')
    return redirect('admin_panel')
