from django.contrib import admin
from django.urls import path, include
from learning import views as learning_views
from . import views
from users import views as user_views
from django.contrib.auth.views import LogoutView
from users import views as user_views
from django.contrib.auth.forms import UserCreationForm

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register_school/', user_views.register_school_page, name='register_school'),
    path('register/', user_views.register_page, name='register'),
    path('password-reset/', user_views.ResetPasswordView.as_view(), name='password_reset'),
    path('choose-role/', user_views.choose_role, name='choose_role'),
    path('login/student/', user_views.student_login, name='student_login'),
    path('login/teacher/', user_views.teacher_login, name='teacher_login'),
    path('login/school_admin/', user_views.school_admin_login, name='school_admin_login'),
    path('login/parent/', user_views.parent_login, name='parent_login'),
    path('logout/', views.custom_logout, name='logout'),


    path('upload/', user_views.UploadView.as_view()),
    #path('login/', user_views.custom_login, name='login'),
    path('student_dashboard/', views.student_dashboard, name='student_dashboard'),
    path('teacher_dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('school_admin_dashboard/', views.school_admin_dashboard, name='school_admin_dashboard'),
    path('parent_dashboard/', views.parent_dashboard, name='parent_dashboard'),

    path('learning/', include('learning.urls'))

]
