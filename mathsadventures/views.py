from django.db.models import Count
from schooladmin.forms import ParentForm
from users.models import Parent, Student, Teacher, SchoolAdmin, School, SchoolClass, ClassTeacher, ParentStudent
from datetime import datetime, timedelta
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth import logout
from .decorators import student_user, teacher_user, school_admin_user, parent_user


@login_required
@student_user
def student_dashboard(request):
    return render(request, 'student_dashboard.html', {'message': 'Welcome to the Student Dashboard'})


@login_required
@school_admin_user
def school_admin_dashboard(request):
    return render(request, 'school_admin_dashboard.html', {'message': 'Welcome to the School Admin Dashboard'})

@login_required
@teacher_user
def teacher_dashboard(request):
    teacher_user = request.user
    username = teacher_user.username
    teacher = Teacher.objects.get(username=username)

    class_teachers = ClassTeacher.objects.filter(teacher_id=teacher)
    classes = [teacher.school_class_id for teacher in class_teachers]

    students = Student.objects.filter(school_class__in=classes)

    now = datetime.now()
    one_week_ago = now - timedelta(days=7)

    top_students = (
        students.filter(questionattempt__attempt_date__gte=one_week_ago)
        .annotate(questions_done=Count('questionattempt'))
        .order_by('-questions_done')[:3]
    )

    context = {
        'classes': classes,
        'top_students': top_students,
    }

    return render(request, 'teacher_dashboard.html', context)

@login_required
@parent_user
def parent_dashboard(request):
    #get parent-student relations
    #get students of the parent
    #pass in student id
    username = request.user.username
    parent = Parent.objects.get(username=username)
    parent_student_relations = ParentStudent.objects.filter(parent_id=parent)
    students = []
    for relation in parent_student_relations:
        student = Student.objects.get(id=relation.student_id.id)
        students.append(student)
    context = {'students': students}

    return render(request, 'parent_dashboard.html', context)

@login_required
@parent_user
def parent_profile(request):
    username = request.user.username
    try:
        parent = Parent.objects.get(username=username)
    except Student.DoesNotExist:
        return HttpResponse("Parent not found.", status=404)

    if request.method == 'POST':
        form = ParentForm(request.POST, instance=parent)
        if form.is_valid():
            form.save()
    else:
        form = ParentForm(instance=parent)

    return render(request, 'parent_profile.html', {'form': form})


def custom_logout(request):
    logout(request)
    return redirect('login')