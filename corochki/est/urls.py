from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='index'),
    path('register', register, name='reg'),
    path('auth', login, name='auth'),
    path('logout', logout_view, name='logout'),
    path('application', application, name='application'),
    path('admin_panel', admin_panel, name='admin_panel'),
    path('accept', accept, name='accept'),
    path('deny', deny, name='deny'),
    path('view-applications', view_applications, name='view_applications')
]
