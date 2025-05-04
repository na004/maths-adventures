from django.http import JsonResponse
from django.shortcuts import render, redirect
from users.models import Student, Teacher, ClassTeacher, SchoolClass
from django.core.paginator import Paginator
from .models import AvatarAnimal, AvatarBackground, StudentCurrentAvatar, StudentAnimal, StudentBackground
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from mathsadventures.decorators import student_user, teacher_user



#teacher page
@login_required
@teacher_user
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

@login_required
@teacher_user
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

    return render(request, 'class_leaderboard.html', {
        'leaderboard': leaderboard,
        'class_name': school_class.class_name,
        'page_obj': page_obj
    })

#student page
@login_required
@student_user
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


@login_required
@student_user
def profile_view(request):
    user = request.user
    student = Student.objects.get(username=user.username)
    coins = student.net_points
    owned_animals = StudentAnimal.objects.filter(student=student).values_list('animal__animal_name', flat=True)
    owned_backgrounds = StudentBackground.objects.filter(student=student).values_list('background__background_name', flat=True)

    all_animals = AvatarAnimal.objects.all()
    all_backgrounds = AvatarBackground.objects.all()

    current_avatar = StudentCurrentAvatar.objects.filter(student=student).first()

    #student clicks an animal or background
    if request.method == "POST":
        item_type = request.POST.get("type")  #animal, background
        item_name = request.POST.get("name")

        if item_type == "animal":
            animal = get_object_or_404(AvatarAnimal, animal_name=item_name)
            #animal not owned already and enough coins
            if animal.animal_name not in owned_animals and student.net_points >= animal.price:
                StudentAnimal.objects.create(student=student, animal=animal)
                student.net_points -= animal.price
                student.save()
                StudentCurrentAvatar.objects.update_or_create(
                    student=student,
                    defaults={"animal": animal, "background": current_avatar.background if current_avatar else None}
                )
            #if animal already owned, just update the current avatar
            elif animal.animal_name in owned_animals:
                StudentCurrentAvatar.objects.update_or_create(
                    student=student,
                    defaults={"animal": animal, "background": current_avatar.background if current_avatar else None}
                )

        elif item_type == "background":
            bg = get_object_or_404(AvatarBackground, background_name=item_name)
            #background not owned already and enough coins
            if bg.background_name not in owned_backgrounds and student.net_points >= bg.price:
                StudentBackground.objects.create(student=student, background=bg)
                student.net_points -= bg.price
                student.save()
                StudentCurrentAvatar.objects.update_or_create(
                    student=student,
                    defaults={"background": bg, "animal": current_avatar.animal if current_avatar else None}
                )
            #if background already owned, just update the current avatar
            elif bg.background_name in owned_backgrounds:
                StudentCurrentAvatar.objects.update_or_create(
                    student=student,
                    defaults={"background": bg, "animal": current_avatar.animal if current_avatar else None}
                )

        return redirect('profile')

    return render(request, 'profile.html', {
        'student': student,
        'all_animals': all_animals,
        'all_backgrounds': all_backgrounds,
        'owned_animals': owned_animals,
        'owned_backgrounds': owned_backgrounds,
        'current_avatar': current_avatar,
        'coins': coins,
    })
