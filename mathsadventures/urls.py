from django.contrib import admin
from django.urls import path, include
from learning import views as learning_views
from . import views, settings
from users import views as user_views
from django.contrib.auth.views import LogoutView
from users import views as user_views
from schooladmin import views as schooladmin_views
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import views as auth_views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),



    path('register/', user_views.register_page, name='register'),
    path('reset-password/', auth_views.PasswordResetView.as_view(template_name="registration/password_reset_form.html"), name='reset_password'),
    path('reset-password-sent/', auth_views.PasswordResetDoneView.as_view(template_name="registration/password_reset_done.html"), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name="registration/password_reset_confirm.html"), name='password_reset_confirm'),
    path('reset-password-complete/', auth_views.PasswordResetCompleteView.as_view(template_name="registration/password_reset_complete.html"), name='password_reset_complete'),


    path('choose-role/', user_views.choose_role, name='choose_role'),
    path('login/student/', user_views.student_login, name='student_login'),
    path('login/teacher/', user_views.teacher_login, name='teacher_login'),
    path('login/school_admin/', user_views.school_admin_login, name='school_admin_login'),
    path('login/parent/', user_views.parent_login, name='parent_login'),
    path('logout/', views.custom_logout, name='logout'),


    #path('upload/', schooladmin_views.UploadView.as_view()),
    #path('login/', user_views.custom_login, name='login'),
    path('student_dashboard/', views.student_dashboard, name='student_dashboard'),
    path('teacher_dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('school_admin_dashboard/', views.school_admin_dashboard, name='school_admin_dashboard'),
    path('parent_dashboard/', views.parent_dashboard, name='parent_dashboard'),


    path('schooladmin/', include('schooladmin.urls')),
    path('learning/', include('learning.urls')),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)