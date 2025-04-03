from django.shortcuts import render

import csv
from django.shortcuts import render, redirect
from django.views import View

from users.models import Student
import pandas as pd
from django.http import HttpResponseRedirect, HttpResponse
from django.shortcuts import render
from .forms import UploadFileForm
import random
from users.models import Teacher, SchoolClass

#password = User.objects.make_random_password()

#https://docs.djangoproject.com/en/4.0/topics/http/file-uploads/

'''
class UploadView(View):
    def get(self, request, *args, **kwargs):
        print("GET request received")
        return render(request, "upload.html", {"form": UploadForm()})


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

def create_student(username, password, first_name, last_name, year_group, school_class, school_id):
    student = Student.objects.create(
        username=username,
        first_name =first_name,
        last_name=last_name,
        year_group=year_group,
        school_class=school_class,
        school_id=school_id

    )
    student.set_password(password)  # Hash the password
    student.save()
    return student

def handle_uploaded_student_file(f, school_id, request):
    csv_reader = pd.read_csv(f, dtype=str)
    student_details = []

    for _, row in csv_reader.iterrows():
        if len(row['first_name']) >= 2:
            first_part = row['first_name'][:2]
        else:
            first_part = row['first_name']

        if len(row['last_name']) >= 2:
            last_part = row['last_name'][-2:]
        else:
            last_part = row['last_name']

        username = first_part + last_part + str(random.randint(10, 99))
        password = str(random.randint(10, 99)) + ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=3))

        try:
            school_class = SchoolClass.objects.get(class_name=row['class'], school_id=school_id)
        except SchoolClass.DoesNotExist:
            from django.contrib import messages
            messages.error(request, f"Error: SchoolClass with name {row['class']} does not exist.")
            return redirect('school_admin_dashboard')

        student = create_student(
            username=username,
            password=password,
            first_name=row['first_name'],
            last_name=row['last_name'],
            year_group=row['year_group'],
            school_class=school_class,
            school_id=school_id
        )

        student_details.append([row['first_name'], row['last_name'], username, password])

    # Return the CSV file *after* all students are processed
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="student_details.csv"'
    writer = csv.writer(response)
    writer.writerow(["First Name", "Last Name", "Username", "Password"])
    writer.writerows(student_details)

    return response


def handle_uploaded_teacher_file(f, school_id):
    pass

def upload_file(request, type):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            school_id = request.user.school_id
            if type == 'students':
                response = handle_uploaded_student_file(request.FILES['file'], school_id, request)
                return response
            else:
                handle_uploaded_teacher_file(request.FILES['file'], school_id)
                return HttpResponseRedirect('/success/url/')
    else:
        form = UploadFileForm()
    return render(request, 'upload.html', {'form': form})  # Keep rendering the form on GET requests


def upload_student_file(request):
    form = UploadFileForm()  # Ensure form is passed
    return render(request, "upload.html", {'form': form})

def upload_teacher_file(request):
    form = UploadFileForm()
    return render(request, "upload.html", {'form': form})

def school_admin_dashboard(request):
    return render(request, 'school_admin_dashboard.html')


