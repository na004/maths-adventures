from django.shortcuts import render
from users.models import Student, Teacher, ClassTeacher, SchoolClass
from django.core.paginator import Paginator

#student page
def class_leaderboard(request):
    student_user = request.user
    username = student_user.username
    student = Student.objects.get(username=username)

    students = Student.objects.filter(school_class=student.school_class).order_by('-total_points')

    paginator = Paginator(students, 10)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    leaderboard = []
    current_rank = page_obj.start_index()
    previous_points = None

    for student in page_obj.object_list:
        if previous_points is not None and student.total_points < previous_points:
            current_rank += 1

        leaderboard.append({'student': student, 'rank': current_rank, 'points': student.total_points})

        previous_points = student.total_points

    return render(request, 'leaderboard.html', {
        'leaderboard': leaderboard,
        'class_name': student.school_class.class_name,
        'page_obj': page_obj
    })


#teacher page

def choose_class_leaderboards(request):
    teacher_user = request.user
    username = teacher_user.username
    teacher = Teacher.objects.get(username=username)

    class_teachers = ClassTeacher.objects.filter(teacher_id=teacher)
    print(f"DEBUG: Class teachers retrieved - {class_teachers}")  # Debugging line
    classes = []
    for class_teacher in class_teachers:
        classes.append(class_teacher.school_class_id)

    return render(request, 'choose_class_leaderboards.html', {
        'classes': classes
    })

def view_class_leaderboard(request, school_class_id):
    teacher_user = request.user
    username = teacher_user.username
    teacher = Teacher.objects.get(username=username)
    school_class = SchoolClass.objects.get(pk=school_class_id)

    students = Student.objects.filter(school_class=school_class).order_by('-total_points')

    paginator = Paginator(students, 10)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    leaderboard = []
    current_rank = page_obj.start_index()
    previous_points = None

    for student in page_obj.object_list:
        if previous_points is not None and student.total_points < previous_points:
            current_rank += 1

        leaderboard.append({'student': student, 'rank': current_rank, 'points': student.total_points})

        previous_points = student.total_points

    return render(request, 'leaderboard.html', {
        'leaderboard': leaderboard,
        'class_name': school_class.class_name,
        'page_obj': page_obj
    })

def see_avatar(request):
    return render(request, 'combined_avatar.html')
