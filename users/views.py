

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

###### change login return render
def custom_login(request, role):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)

            if user is not None:
                # 🔐 Role validation based on role string
                role_valid = (
                    (role == 'student' and hasattr(user, 'student')) or
                    (role == 'teacher' and hasattr(user, 'teacher')) or
                    (role == 'school_admin' and hasattr(user, 'schooladmin')) or
                    (role == 'parent' and hasattr(user, 'parent'))
                )

                if role_valid:
                    login(request, user)
                    return redirect(f'{role}_dashboard')
                else:
                    return render(request, f'{role}_login.html', {
                        'form': form,
                        'error': "You're not allowed to log in from this portal.",
                    })

        return render(request, f'{role}_login.html', {
            'form': form,
            'error': 'Invalid username or password.',
        })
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
            school_admin.school_id = school
            school_admin.username = school_admin_form.cleaned_data['email']
            school_admin.save()

            messages.success(request, f"Account created for {school_admin.username} with school {school.school_name}")

            return redirect('school_admin_login')
    context = {'school_admin_form': school_admin_form, 'school_form': school_form}
    return render (request, 'register.html', context)
