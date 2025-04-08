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

    path('manage_students/', views.manage_students, name='manage_students'),
    path('add_student/', views.add_student, name='add_student'),
    path('edit_student/<int:student_id>/', views.edit_student, name='edit_student'),
    path('delete_student/<int:student_id>', views.delete_student, name='delete_student'),
    path('reset_student_password/<int:student_id>/', views.reset_student_password, name='reset_student_password'),
    path('add_student_parent/<int:student_id>/', views.add_student_parent, name='add_student_parent'),
    path('delete_student_parent/<int:student_id>/', views.delete_student_parent, name='delete_student_parent'),
    path('delete_student_parent/<int:student_id>/<int:parent_student_id>/', views.delete_student_parent, name='delete_student_parent'),
    path('add_student_parent/<int:student_id>/<int:parent_student_id>/', views.add_student_parent, name='add_student_parent'),


    path('manage_teachers/', views.manage_teachers, name='manage_teachers'),
    path('add_teacher/', views.add_teacher, name='add_teacher'),
    path('edit_teacher/<int:teacher_id>/', views.edit_teacher, name='edit_teacher'),
    path('delete_teacher/<int:teacher_id>/', views.delete_teacher, name='delete_teacher'),
    #path('delete_teacher_class/<int:teacher_id>/', views.delete_teacher_class, name='delete_teacher_class'),
    path('delete_teacher_class/<int:teacher_id>/<int:class_teacher_id>/', views.delete_teacher_class, name='delete_teacher_class'),


    path('manage_classes/', views.manage_classes, name='manage_classes'),
    path('add_class/', views.add_class, name='add_class'),
    path('edit_class/<int:class_id>/', views.edit_class, name='edit_class'),
    path('delete_class/<int:class_id>/', views.delete_class, name='delete_class'),

    path('manage_parents/', views.manage_parents, name='manage_parents'),
    path('school_admin_settings/', views.school_admin_settings, name='school_admin_settings'),

    path('accounts/reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'), name='password_reset_confirm'),
    path('logout/', views.logout_view, name='logout'),
]
