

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
from .forms import UploadForm, CreateSchoolAdminForm, CreateSchoolForm

from csv import DictReader
from io import TextIOWrapper
from .forms import UploadForm, TeacherForm


from django.template.loader import get_template
from django.core.mail import EmailMultiAlternatives
from .models import SchoolAdmin, School

from django.urls import reverse_lazy
from django.contrib.auth.views import PasswordResetView
from django.contrib.messages.views import SuccessMessageMixin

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

def create_student(username, password, year_group, school_class, teacher_id, school_id):
    student = Student.objects.create(
        username=username,
        year_group=year_group,
        school_class=school_class,
        teacher_id=teacher_id,
        school_id=school_id
    )
    student.set_password(password)  # Hash the password
    student.save()
    return student

class UploadView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "upload.html", {"form": UploadForm()})
'''
    def post(self, request, *args, **kwargs):
        ##products_file = request.FILES["products_file"]
        ##rows = TextIOWrapper(products_file, encoding="utf-8", newline="")
        for row in DictReader(rows):
            form = TeacherForm(row)
            form.save()
        return render(request, "upload.html", {"form": UploadForm()})
'''

#csv file - teachers -> email, first_name, last_name (username=email) -> reset password
#classes -> name, teacher
# students -> first_name, last_name, class, year_group


#parents+teachers+school_admin
class ResetPasswordView(SuccessMessageMixin, PasswordResetView):
    template_name = 'password_reset.html'
    email_template_name = 'password_reset_email.html'
    subject_template_name = 'password_reset_subject'
    success_message = "We've emailed you instructions for setting your password, " \
                      "if an account exists with the email you entered. You should receive them shortly." \
                      " If you don't receive an email, " \
                      "please make sure you've entered the address you registered with, and check your spam folder."
    success_url = reverse_lazy('choose_role')

def register_page(request):
    form = CreateSchoolAdminForm()
    if request.method == 'POST':
        form = CreateSchoolAdminForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect('choose_role')

    context = {'form': form}
    return render (request, 'register.html', context)

def register_school_page(request):
    form = CreateSchoolForm()
    if request.method == 'POST':
        form = CreateSchoolForm(request.POST)
        if form.is_valid():
            return redirect('register')
    context = {'form': form}
    return render(request, 'register_school.html', context)