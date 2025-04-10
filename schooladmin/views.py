

import csv
import io

import messages
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from users.models import CustomUser, Student, Parent, SchoolClass, School, ClassTeacher, ParentStudent, Teacher, SchoolAdmin
from wonderwords import RandomWord
import random
from .forms import StudentForm, AddStudentForm, AddTeacherForm, AddClassForm, SchoolSettingsForm
from django.contrib import messages

def school_admin_dashboard(request):
    school_admin = request.user.schooladmin
    if not hasattr(school_admin, 'schooladmin'):
        return HttpResponse("Not a valid school admin.", status=403)
    school = school_admin.school_id
    no_students = Student.objects.filter(school_id=school).count()
    no_teachers = Teacher.objects.filter(school_id=school).count()
    no_classes = SchoolClass.objects.filter(school_id=school).count()

    print(f"Number of students: {no_students}")
    print(f"Number of teachers: {no_teachers}")
    print(f"Number of classes: {no_classes}")

    context = {
        'no_students': no_students,
        'no_teachers': no_teachers,
        'no_classes': no_classes
    }

    return render(request, 'school_admin_dashboard.html', context)

def generate_password():
    r = RandomWord()
    while True:
        try:
            num1 = random.randint(3, 5)
            num2 = 6 - num1
            word1 = r.word(word_min_length=num1, word_max_length=num1)
            word2 = r.word(word_min_length=num2, word_max_length=num2)
            password = (
                word1.capitalize()
                + word2
                + str(random.randint(10, 99))
                + random.choice('!@#$%^&*()')
            )
            return password
        except Exception:
            continue

def upload_students(request):
    return None

def manage_students(request):
    school_admin = request.user.schooladmin
    school = school_admin.school_id
    students = Student.objects.filter(school_id=school)

    if request.method == 'POST' and request.FILES.get('csv_file'):
        csv_file = request.FILES['csv_file']
        decoded_file = csv_file.read().decode('utf-8')
        io_string = io.StringIO(decoded_file)
        reader = csv.DictReader(io_string)

        created_students = []

        for row in reader:
            first_name = row.get('First Name', '').strip()
            last_name = row.get('Last Name', '').strip()
            class_name = row.get('Class Name', '').strip()
            year_group = row.get('Year Group', '').strip()

            # Get parent emails safely
            parent_email_1 = row.get('Parent Email 1') or ''
            parent_email_2 = row.get('Parent Email 2') or ''
            parent_email_1 = parent_email_1.strip()
            parent_email_2 = parent_email_2.strip()

            parent_emails = [email for email in [parent_email_1, parent_email_2] if email]

            # Find the class (must exist)
            try:
                school_class = SchoolClass.objects.get(class_name=class_name, school_id=school)
            except SchoolClass.DoesNotExist:
                return HttpResponse(f"Class '{class_name}' not found in your school.", status=400)

            # Generate username
            username = (last_name[:4] + first_name[0]).lower() + str(random.randint(10, 99))
            while CustomUser.objects.filter(username=username).exists():
                username += str(random.randint(1, 9))

            password = generate_password()

            # Create the student account
            student_user = Student.objects.create_user(
                username=username,
                password=password,
                role='student',
                year_group=year_group,
                school_class=school_class,
                school_id=school
            )
            student_user.first_name = first_name
            student_user.last_name = last_name
            student_user.save()

            # Link parent accounts (if any)
            for email in parent_emails:
                parent_user, created = Parent.objects.get_or_create(
                    email=email,
                    defaults={
                        'username': email[0] + str(random.randint(100, 999)),
                        'role': 'parent'
                    },
                    is_active=True
                )

                if created:
                    parent_user.set_unusable_password()
                    parent_user.save()

                    user_to_reset = CustomUser.objects.get(username=parent_user.username)
                    uid = urlsafe_base64_encode(force_bytes(user_to_reset.pk))
                    token = default_token_generator.make_token(user_to_reset)
                    reset_url = f"{request.scheme}://{request.get_host()}/reset/{uid}/{token}/"

                    send_mail(
                        subject='Set your password for MathsAdventures',
                        message=(
                            f'Your parent account has been created.\n\n'
                            f'Username: {parent_user.username}\n'
                            f'Set your password here: {reset_url}'
                        ),
                        from_email='REMOVED_EMAIL',
                        recipient_list=[email],
                    )

                ParentStudent.objects.get_or_create(parent_id=parent_user, student_id=student_user)

            # Record for the downloadable CSV
            created_students.append({
                'first_name': first_name,
                'last_name': last_name,
                'username': username,
                'password': password
            })

        # Create CSV response
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="created_students.csv"'
        writer = csv.writer(response)
        writer.writerow(['Student Name', 'Username', 'Password'])
        for s in created_students:
            writer.writerow([s['first_name'], s['last_name'], s['username'], s['password']])
        return response

    return render(request, 'manage_students.html', {'students': students})


def add_student(request):
    if request.method == 'POST':
        print("POST request received")
        form = AddStudentForm(request.POST)
        if form.is_valid():
            print("Form is valid")
            student = form.save(commit=False)
            student.school_id = request.user.schooladmin.school_id

            username = (student.last_name[:4] + student.first_name[0]).lower()
            username = username + str(random.randint(10, 99))
            while CustomUser.objects.filter(username=username).exists():
                username = username + str(random.randint(1, 9))
            password = generate_password()

            student.username = username
            student.set_password(password)

            student.save()

            parent_emails = [
                request.POST.get('parent_email_1'),
                request.POST.get('parent_email_2')
            ]
            parent_emails = [email for email in parent_emails if email]

            for email in parent_emails:
                parent_user, created = Parent.objects.get_or_create(
                    email=email,
                    defaults={'username': email[0] + str(random.randint(100, 999)), 'role': 'parent'},
                    is_active=True
                )

                if created:
                    parent_user.is_active = True
                    parent_user.set_unusable_password()
                    parent_user.save()

                    user_to_reset = CustomUser.objects.get(username=parent_user.username)
                    uid = urlsafe_base64_encode(force_bytes(user_to_reset.pk))
                    token = default_token_generator.make_token(user_to_reset)
                    reset_url = f"{request.scheme}://{request.get_host()}/reset/{uid}/{token}/"

                    send_mail(
                        subject='Set your password for MathsAdventures',
                        message=f'Your parent account has been made. Your username is {parent_user.username}. Set your password here: {reset_url}',
                        from_email='REMOVED_EMAIL',
                        recipient_list=[email],
                    )
                else:
                    send_mail(
                        subject='You’ve been linked to a student on MathsAdventures',
                        message='You’ve been added as a parent to a student. You can now log in and track their progress.',
                        from_email='REMOVED_EMAIL',
                        recipient_list=[email],
                    )

                ParentStudent.objects.get_or_create(parent_id=parent_user, student_id=student)
            response = HttpResponse(content_type='text/csv')
            response['Content-Disposition'] = 'attachment; filename="created_students.csv"'
            writer = csv.writer(response)
            writer.writerow(['Student Name', 'Username', 'Password'])
            writer.writerow([student.first_name + ' ' + student.last_name, student.username, password])
            return response

    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})

def edit_student(request, student_id):
    try:
        student = Student.objects.get(student_id=student_id)
    except Student.DoesNotExist:
        return HttpResponse("Student not found.", status=404)

    if request.method == 'POST' and 'parent_id' not in request.POST:
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()

        parent_emails = [
            request.POST.get("parent_email_1", "").strip(),
            request.POST.get("parent_email_2", "").strip()
        ]
        parent_emails = [email for email in parent_emails if email]

        for email in parent_emails:
            parent_user, created = Parent.objects.get_or_create(
                email=email,
                defaults={
                    'username': email[0] + str(random.randint(100, 999)),
                    'role': 'parent',
                    'is_active': True
                }
            )

            if created:
                parent_user.set_unusable_password()
                parent_user.save()

                # Send reset password email
                uid = urlsafe_base64_encode(force_bytes(parent_user.pk))
                token = default_token_generator.make_token(parent_user)
                reset_url = f"{request.scheme}://{request.get_host()}/reset/{uid}/{token}/"

                send_mail(
                    subject='Set your password for MathsAdventures',
                    message=f'Your parent account has been created. Username: {parent_user.username}\nSet your password here: {reset_url}',
                    from_email='REMOVED_EMAIL',
                    recipient_list=[email],
                )
            else:
                # Parent already exists, send notification email
                send_mail(
                    subject='You’ve been linked to your child on MathsAdventures',
                    message=f'You have been linked to a student account on MathsAdventures.',
                    from_email='REMOVED_EMAIL',
                    recipient_list=[email],
                )

            # Create ParentStudent link if not already exists
            ParentStudent.objects.get_or_create(parent_id=parent_user, student_id=student)
        return redirect('edit_student', student_id=student_id)

    else:
        form = StudentForm(instance=student)

    parent_student_relations = ParentStudent.objects.filter(student_id=student).select_related('parent_id')
    return render(request, 'edit_student.html', {
          'form': form,
          'student': student,
          'parent_student_relations': parent_student_relations,
          'edit_student': True,
    })

def delete_student(request, student_id):
    try:
        student = Student.objects.get(student_id=student_id)
        student.delete()
        return redirect('manage_students')
    except Student.DoesNotExist:
        return HttpResponse("Student not found.", status=404)

def reset_student_password(request, student_id):
    try:
        student = Student.objects.get(student_id=student_id)
        new_password = generate_password()
        student.set_password(new_password)
        student.save()
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="created_students.csv"'
        writer = csv.writer(response)
        writer.writerow(['Student Name', 'Username', 'Password'])
        writer.writerow([student.first_name + ' ' + student.last_name, student.username, new_password])
        return response

    except Student.DoesNotExist:
        return HttpResponse("Student not found.", status=404)

def add_student_parent(request, student_id):
    return None
def delete_student_parent(request, student_id, parent_student_id):
    if request.method == 'POST':
        try:
            student = Student.objects.get(student_id=student_id)
            parent_student = ParentStudent.objects.get(id=parent_student_id)

            if parent_student.student_id_id == student.student_id:
                parent_student.delete()
        except (Student.DoesNotExist, ParentStudent.DoesNotExist):
            return HttpResponse("Not found", status=404)

    return redirect('edit_student', student_id=student_id)

def manage_teachers(request):
    school_admin = request.user.schooladmin
    school = school_admin.school_id
    teachers = Teacher.objects.filter(school_id=school)
    return render(request, 'manage_teachers.html', {'teachers': teachers})

def add_teacher(request):
    if request.method == 'POST':
        print("POST request received")
        form = AddTeacherForm(request.POST)
        if form.is_valid():
            print("Form is valid")
            teacher = form.save(commit=False)
            school_admin = request.user.schooladmin
            school = school_admin.school_id
            teacher.school_id = school

            username = teacher.email
            while CustomUser.objects.filter(username=username).exists():
                username = username + str(random.randint(1, 9))

            teacher.is_active = True
            teacher.username = username
            teacher.set_unusable_password()
            teacher.save()

            user_to_reset = CustomUser.objects.get(username=teacher.username)
            uid = urlsafe_base64_encode(force_bytes(user_to_reset.pk))
            token = default_token_generator.make_token(user_to_reset)
            reset_url = f"{request.scheme}://{request.get_host()}/reset/{uid}/{token}/"

            send_mail(
                subject='Set your password for MathsAdventures',
                message=f'Your teacher account has been created. Your username is {teacher.username} Set your password here: {reset_url}',
                from_email='REMOVED_EMAIL',
                recipient_list=[teacher.email],
            )
            return redirect('manage_teachers')

    else:
        form = AddTeacherForm()

    return render(request, 'add_teacher.html', {'form': form})


def edit_teacher(request, teacher_id):
    try:
        teacher = Teacher.objects.get(teacher_id=teacher_id)
    except Teacher.DoesNotExist:
        return HttpResponse("Teacher not found.", status=404)

    if request.method == 'POST' and 'class_id' not in request.POST:
        form = AddTeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            return redirect('manage_teachers')
    else:
        form = AddTeacherForm(instance=teacher)

    if request.method == 'POST' and 'class_id' in request.POST:
        class_id = request.POST.get('class_id')
        try:
            school_class = SchoolClass.objects.get(school_class_id=class_id)
            if not ClassTeacher.objects.filter(teacher_id=teacher, school_class_id=school_class).exists():
                ClassTeacher.objects.create(teacher_id=teacher, school_class_id=school_class)
        except SchoolClass.DoesNotExist:
            return HttpResponse("Class not found.", status=404)
        return redirect('edit_teacher', teacher_id=teacher_id)

    teacher_class_relations = ClassTeacher.objects.filter(teacher_id=teacher).select_related('school_class_id')
    linked_class_ids = teacher_class_relations.values_list('school_class_id__school_class_id', flat=True)
    available_classes = SchoolClass.objects.exclude(school_class_id__in=linked_class_ids).filter(
        school_id=teacher.school_id)

    return render(request, 'edit_teacher.html', {
        'form': form,
        'teacher': teacher,
        'teacher_class_relations': teacher_class_relations,
        'available_classes': available_classes,
    })

def delete_teacher(request, teacher_id):
    try:
        teacher = Teacher.objects.get(teacher_id=teacher_id)
        teacher.delete()
        return redirect('manage_teachers')
    except Teacher.DoesNotExist:
        return HttpResponse("Teacher not found.", status=404)

def delete_teacher_class(request, teacher_id, class_teacher_id):
    try:
        class_teacher = ClassTeacher.objects.get(teacher_id=teacher_id, class_teacher_id=class_teacher_id)
        class_teacher.delete()
        return redirect('edit_teacher', teacher_id=teacher_id)
    except ClassTeacher.DoesNotExist:
        return HttpResponse("Class teacher assignment not found.", status=404)

def manage_classes(request):
    classes = SchoolClass.objects.filter(school_id=request.user.schooladmin.school_id)
    return render(request, 'manage_classes.html', {'classes': classes})

def add_class(request):
    if request.method == 'POST':
        print("POST request received")
        form = AddClassForm(request.POST)
        if form.is_valid():
            print("Form is valid")
            school_class = form.save(commit=False)
            school_admin = request.user.schooladmin
            school = school_admin.school_id
            school_class.school_id = school
            school_class.save()

            return redirect('manage_classes')

    else:
        form = AddClassForm()

    return render(request, 'add_class.html', {'form': form})

def edit_class(request, class_id):
    try:
        school_class = SchoolClass.objects.get(school_class_id=class_id)
    except SchoolClass.DoesNotExist:
        return HttpResponse("Student not found.", status=404)

    if request.method == 'POST':
        form = AddClassForm(request.POST, instance=school_class)
        if form.is_valid():
            form.save()
            return redirect('manage_classes')
    else:
        form = AddClassForm(request.POST, instance=school_class)

    return render(request, 'edit_class.html', {
        'form': form,
        'school_class': school_class,
    })

def delete_class(request, class_id):
    try:
        school_class = SchoolClass.objects.get(school_class_id=class_id)
        school_class.delete()
        return redirect('manage_classes')
    except SchoolClass.DoesNotExist:
        return HttpResponse("Class not found.", status=404)

def manage_parents(request):
    students_in_school = Student.objects.filter(school_id=request.user.schooladmin.school_id)
    parents = Parent.objects.filter(
        parentstudent__student_id__in=students_in_school
    ).distinct()

    return render(request, 'manage_parents.html', {'parents': parents})

def add_parent(request):
    return None

def school_admin_settings(request):
    school_admin = request.user
    school = school_admin.schooladmin.school_id

    print("First name:", school_admin.schooladmin.first_name)
    print("Last name:", school_admin.schooladmin.last_name)

    if request.method == 'POST':
        form = SchoolSettingsForm(request.POST, instance=school)
        if form.is_valid():
            form.save()
            return redirect('school_admin_settings')
        else:
            print(form.errors)
    else:
        form = SchoolSettingsForm(instance=school)

    return render(request, 'school_admin_settings.html', {
        'form': form,
        'school_admin': school_admin,
    })

def logout_view(request):
    return redirect('school_admin_login')