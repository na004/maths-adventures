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
from users.models import Teacher, SchoolClass, Student, SchoolAdmin, School

from django.shortcuts import render
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage

import csv
import io
import random
import string

from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from users.models import CustomUser, Student, Parent, SchoolClass, School, ParentStudent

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

'''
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
    return upload_file(request, type='students')

def handle_uploaded_file(request):
    if request.method == 'POST' and request.FILES['file']:
        uploaded_file = request.FILES['file']
        fs = FileSystemStorage()

        # Save the uploaded file with a unique name
        filename = fs.save(uploaded_file.name, uploaded_file)
        file_url = fs.url(filename)

        return HttpResponse(f"File uploaded successfully: <a href='{file_url}'>Download it here</a>")

    return render(request, 'upload1.html')


def upload_teacher_file(request):
    form = UploadFileForm()
    return render(request, "upload.html", {'form': form})



def success_page(request):
    return render(request, 'success.html')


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

def handle_uploaded_file(f,school_id ):
    file_name = f.name
    ##with open(f"{file_name}.csv", "wb+") as destination:
        #for chunk in f.chunks():
            #destination.write(chunk)
    with open(f"{file_name}.csv", newfrom .models import CustomUser, Student, Parent, SchoolClass, School, ParentStudentline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            username = row['first_name'][:2] + row['last_name'][-2:] + str(random.randint(10, 99))
            password = str(random.randint(10, 99)) + ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=3))
            school_class = SchoolClass.objects.get(class_name=row['class'], school_id=school_id)
            student = create_student(username, password, row['first_name'], row['last_name'], row['year_group'], school_class, school_id)

def upload_student_file(request):
    school_id = request.user.school_id
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            handle_uploaded_file(request.FILES["file"], school_id)
            return HttpResponseRedirect("/success/url/")
    else:
        form = UploadFileForm()
    return render(request, "upload.html", {"form": form})
    '''
def school_admin_dashboard(request):
    return render(request, 'school_admin_dashboard.html')

def generate_password(length=8):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def upload_students(request):
    if request.method == 'POST' and request.FILES.get('csv_file'):
        csv_file = request.FILES['csv_file']
        decoded_file = csv_file.read().decode('utf-8')
        io_string = io.StringIO(decoded_file)
        reader = csv.DictReader(io_string)

        school_admin = request.user.schooladmin
        if not hasattr(school_admin, 'schooladmin'):
            return HttpResponse("Not a valid school admin.", status=403)


        school = school_admin.school_id
        created_students = []

        for row in reader:
            student_name = row['Student Name'].strip()
            class_name = row['Class Name'].strip()
            year_group = row['Year Group'].strip()
            parent_emails = [row.get('Parent Email 1', '').strip(), row.get('Parent Email 2', '').strip()]
            parent_emails = [email for email in parent_emails if email]

            # Get or create SchoolClass
            try:
                school_class = SchoolClass.objects.get(class_name=class_name, school_id=school)
            except SchoolClass.DoesNotExist:
                return HttpResponse(f"Class '{class_name}' not found in your school.", status=400)

            # Generate username and password
            base_username = ''.join(student_name.lower().split())
            username = base_username + str(random.randint(100, 999))
            while CustomUser.objects.filter(username=username).exists():
                username = base_username + str(random.randint(100, 999))
            password = generate_password()

            # Create Student account
            student_user = Student.objects.create_user(
                username=username,
                password=password,
                role='student',
                year_group=year_group,
                total_points=0,
                net_points=0,
                school_class=school_class,
                school_id=school
            )
            student_user.first_name = student_name.split()[0]
            student_user.last_name = ' '.join(student_name.split()[1:])
            student_user.save()

            # Handle Parents
            '''
            for email in parent_emails:
                parent_user, created = Parent.objects.get_or_create(
                    email=email,
                    defaults={'username': email.split('@')[0] + str(random.randint(100, 999)), 'role': 'parent'}
                )
                if created:
                    uid = urlsafe_base64_encode(force_bytes(parent_user.pk))
                    token = default_token_generator.make_token(parent_user)
                    reset_url = f"{request.scheme}://{request.get_host()}/accounts/reset/{uid}/{token}/"
                    send_mail(
                        subject='Set your password for Math Game',
                        message=f'Please set your password here: {reset_url}',
                        from_email='noreply@mathgame.com',
                        recipient_list=[email],
                    )

                # Create ParentStudent link
                ParentStudent.objects.get_or_create(parent_id=parent_user, student_id=student_user)
            '''

            created_students.append({
                'name': student_name,
                'username': username,
                'password': password
            })

        # Downloadable CSV response
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="created_students.csv"'
        writer = csv.writer(response)
        writer.writerow(['Student Name', 'Username', 'Password'])
        for s in created_students:
            writer.writerow([s['name'], s['username'], s['password']])
        return response

    return render(request, 'upload_students.html')