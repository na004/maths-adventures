

from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

# Create your views here.
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from users.models import Student
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.views.generic.base import View

from . import forms
from .forms import  CreateSchoolAdminForm, CreateSchoolForm

from csv import DictReader
from io import TextIOWrapper


from django.template.loader import get_template
from django.core.mail import EmailMultiAlternatives
from .models import SchoolAdmin, School

from django.urls import reverse_lazy
from django.contrib.auth.views import PasswordResetView
from django.contrib.messages.views import SuccessMessageMixin

from django.contrib import messages

def choose_role(request):
    return render(request, "choose_role.html")

def student_login(request):
    return custom_login(request, 'student')

def teacher_login(request):
    return custom_login(request, 'teacher')

def school_admin_login(request):
    return custom_login(request, 'school_admin')

def parent_login(request):
    return custom_login(request, 'parent')

def custom_login(request, role):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)

            print("Username:", username)
            print("Password:", password)
            print("Authenticated User:", user)

            if user is not None:
                login(request, user)
                print("Authentication successful for user:", username)
                print("User role:", role)
                print(role)

                return redirect(f'{role}_dashboard')
            else:
                print("Authentication failed for user:", username)
                return render(request, 'login1.html', {'form': form, 'error': 'Invalid username or password'})
        else:
            print("Form errors:", form.errors)
            return render(request, 'login1.html', {'form': form, 'error': 'Form is invalid'})
    else:
        form = AuthenticationForm()
    return render(request, f'{role}_login.html', {'form': form})

def register_page(request):
    school_admin_form = CreateSchoolAdminForm()
    school_form = CreateSchoolForm()
    if request.method == 'POST':
        school_admin_form = CreateSchoolAdminForm(request.POST)
        school_form = CreateSchoolForm(request.POST)
        if school_form.is_valid() and school_admin_form.is_valid():
            school = school_form.save()
            school_id = school.school_id
            school_admin = school_admin_form.save(commit=False)
            school_admin.school_id = school_id
            school_admin.school = school
            # no errors during registration, however no school_id is being saved to school_admin
            #school_admin.school_id = school causes error
            school_admin.save()

            messages.success(request, f"Account created for {school_admin.username} with school {school.school_name}")

            return redirect('school_admin_login')
    context = {'school_admin_form': school_admin_form, 'school_form': school_form}
    return render (request, 'register.html', context)
