from django.contrib import admin
from django.urls import path, include
from mathsadventures import views as mathsadventures_views
from learning import views as learning_views
from . import views
from users import views as user_views
from django.contrib.auth.views import LogoutView
from users import views as user_views
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import views as auth_views


'''
    path('upload/students/', views.upload_student_file, name='upload_student_file'),
    path('upload/teachers/', views.upload_teacher_file, name='upload_teacher_file'),
    path('upload/', views.handle_uploaded_file, name='handle_uploaded_file'),
    path('success/url/', views.success_page, name='success_url'),
'''
urlpatterns = [
    path('school_admin_dashboard/', views.school_admin_dashboard, name='school_admin_dashboard'),
    path('upload_students/', views.upload_students, name='upload_students'),
]
