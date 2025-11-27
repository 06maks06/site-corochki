from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='index'),
    path('register', register, name='reg'),
    path('auth', login, name='auth'),
    path('logout', logout_view, name='logout'),
    path('application', application, name='application'),
    path('admin_panel', admin_panel, name='admin_panel'),
    path('view-applications', view_applications, name='view_applications'),
    path('complete-course/<int:app_id>/', complete_course, name='complete_course')
]
