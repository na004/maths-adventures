
from django.shortcuts import render
from django.utils import timezone

from learning.models import Topic, QuestionAttempt, Subtopic
import plotly.express as px
from users.models import Student, Teacher, ClassTeacher, SchoolClass, CustomUser
from mathsadventures.decorators import student_user, teacher_user, school_admin_user, parent_user
from django.contrib.auth.decorators import login_required

def get_topic_progress(student):
    topics = list(Topic.objects.all().values_list("topic_name", flat=True))
    year_group_labels = ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5", "Year 6"]
    year_group_values = [0, 1, 2, 3, 4, 5]

    scores = []

    for topic in topics:
        topic_scores = []
        for year_group in year_group_values:
            subtopics = Subtopic.objects.filter(topic_name=topic, year_group=year_group)

            if not subtopics.exists():
                topic_scores.append(-1)
                continue

            attempts = QuestionAttempt.objects.filter(
                student_id=student,
                subtopic_name__in=subtopics
            )

            total = attempts.count()
            correct = attempts.filter(correct=True).count()

            if total == 0:
                topic_scores.append(-1)
            else:
                percent_correct = round((correct / total) * 100)
                topic_scores.append(percent_correct)

        scores.append(topic_scores)

    fig = px.imshow(
        scores,
        x=year_group_labels,
        y=topics,
        zmin=-1,
        zmax=100,
        color_continuous_scale=[
            [0.0, "#d3d3d3"],   # -1 (missing) = light grey
            [0.00001, "red"],   # 0% correct
            [0.5, "yellow"],    # 50%
            [1.0, "green"]      # 100%
        ]
    )

    fig.update_traces(
        hovertemplate='Year Group: %{x}<br>Topic: %{y}<br>Score: %{z}%',
        xgap=1,
        ygap=1,
        showscale=False
    )

    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor='white',
        plot_bgcolor='white',
        coloraxis_showscale=False,
        xaxis=dict(
            side="top",
            showgrid=False,
            ticks="",
            tickfont=dict(size=18, family="Fredoka", color="black")
        ),
        yaxis=dict(
            showgrid=False,
            ticks="",
            tickfont=dict(size=18, family="Fredoka", color="black"),
        )
    )

    chart = fig.to_html()
    return chart

def get_class_topic_progress(students):
    topics = list(Topic.objects.all().values_list("topic_name", flat=True))
    year_group_labels = ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5", "Year 6"]
    year_group_values = [0, 1, 2, 3, 4, 5]

    scores = []
    student_user_ids = students.values_list('customuser_ptr_id', flat=True)

    for topic in topics:
        topic_scores = []

        for year_group in year_group_values:
            subtopics = Subtopic.objects.filter(topic_name=topic, year_group=year_group)

            if not subtopics.exists():
                topic_scores.append(-1)
                continue


            all_attempts = QuestionAttempt.objects.filter(
                student_id__in=student_user_ids,
                subtopic_name__in=subtopics
            )

            total = all_attempts.count()
            correct = all_attempts.filter(correct=True).count()

            if total == 0:
                topic_scores.append(-1)
            else:
                percent_correct = round((correct / total) * 100)
                topic_scores.append(percent_correct)

        scores.append(topic_scores)

    # Plotting heatmap
    fig = px.imshow(
        scores,
        x=year_group_labels,
        y=topics,
        zmin=-1,
        zmax=100,
        color_continuous_scale=[
            [0.0, "#d3d3d3"],   # -1 = no data
            [0.00001, "red"],
            [0.5, "yellow"],
            [1.0, "green"]
        ]
    )

    fig.update_traces(
        hovertemplate='Year Group: %{x}<br>Topic: %{y}<br>Average: %{z}%',
        xgap=1,
        ygap=1,
        showscale=False
    )

    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor='white',
        plot_bgcolor='white',
        coloraxis_showscale=False,
        xaxis=dict(
            side="top",
            showgrid=False,
            ticks="",
            tickfont=dict(size=18, family="Fredoka", color="black")
        ),
        yaxis=dict(
            showgrid=False,
            ticks="",
            tickfont=dict(size=18, family="Fredoka", color="black"),
        )
    )

    chart = fig.to_html()
    return chart

def get_subtopic_progress(student):
    topic_groups = {}

    topics = Topic.objects.all()
    for topic in topics:
        subtopics = []

        for subtopic in topic.subtopics.all():
            attempts = QuestionAttempt.objects.filter(student_id=student, subtopic_name=subtopic)

            correct_answers = attempts.filter(correct=True).count()
            total_answers = attempts.count()

            if total_answers > 0:
                score = round((correct_answers / total_answers) * 100)
            else:
                score = 0

            subtopics.append({
                'name': subtopic.subtopic_description,
                'score': score,
                'year': subtopic.year_group,
            })

        topic_groups[topic.topic_name] = subtopics

    return topic_groups

def get_class_subtopic_progress(students):
    topic_groups = {}

    topics = Topic.objects.all()

    student_user_ids = students.values_list('customuser_ptr_id', flat=True)

    for topic in topics:
        subtopics = []
        for subtopic in topic.subtopics.all():

            all_attempts = QuestionAttempt.objects.filter(
                student_id__in=student_user_ids,
                subtopic_name=subtopic
            )

            correct_answers = all_attempts.filter(correct=True).count()
            total_answers = all_attempts.count()

            if total_answers > 0:
                score = round((correct_answers / total_answers) * 100)
            else:
                score = 0

            subtopics.append({
                'name': subtopic.subtopic_description,
                'score': score,
                'year': subtopic.year_group,
            })

        topic_groups[topic.topic_name] = subtopics
    return topic_groups

#student page
@login_required
@student_user
def progress_page(request):
    return render(request, 'student_progress_page.html')

@login_required
@student_user
def show_topic_progress(request):
    student = request.user
    chart = get_topic_progress(student)
    return render(request, 'student_progress_heatmap.html', {'chart': chart})

@login_required
@student_user
def show_subtopic_progress(request):
    student = request.user
    topic_groups = get_subtopic_progress(student)
    return render(request, 'student_subtopic_progress.html', {'topic_groups': topic_groups})


def get_best_subtopics(student):
    subtopics = Subtopic.objects.all()
    best_subtopics = []
    username = student.username
    student_s = Student.objects.get(username=username)

    for subtopic in subtopics:
        if int(subtopic.year_group) >= int(student_s.year_group):
            attempts = QuestionAttempt.objects.filter(student_id=student, subtopic_name=subtopic)
            total = attempts.count()
            correct = attempts.filter(correct=True).count()

            if total > 0:
                percent_correct = round((correct / total) * 100)
                best_subtopics.append((subtopic, percent_correct))

    best_subtopics.sort(key=lambda x: x[1])
    return best_subtopics[:3]

def get_worst_subtopics(student):
    subtopics = Subtopic.objects.all()
    worst_subtopics = []
    username = student.username
    student_s = Student.objects.get(username=username)

    for subtopic in subtopics:
        if int(subtopic.year_group) <= int(student_s.year_group):
            attempts = QuestionAttempt.objects.filter(student_id=student, subtopic_name=subtopic)
            total = attempts.count()
            correct = attempts.filter(correct=True).count()

            if total > 0:
                percent_correct = round((correct / total) * 100)
                worst_subtopics.append((subtopic, percent_correct))

    worst_subtopics.sort(key=lambda x: x[1])
    return worst_subtopics[:3]

def get_no_of_questions_attempted_this_week(student):
    now = timezone.now()

    start_of_week = now - timezone.timedelta(days=now.weekday())

    attempts_this_week = QuestionAttempt.objects.filter(
        student_id=student,
        attempt_date__gte=start_of_week
    )

    return attempts_this_week.count()

#parent page
@login_required
@parent_user
def parent_progress_page(request, student_id):
    student = Student.objects.get(id=student_id)
    username = student.username
    student_user = CustomUser.objects.get(username=username)

    # get best topics in student's year group
    question_attempts = QuestionAttempt.objects.filter(student_id=student_user)
    if question_attempts.exists():
        best_subtopics = get_best_subtopics(student_user)
        best_subtopics_s = []
        for subtopic in best_subtopics:
            best_subtopics_s.append(subtopic[0])
        print(f"DEBUG: Best subtopics - {best_subtopics_s}")

        # get worst topics (up to year group of student)
        worst_subtopics = get_worst_subtopics(student_user)
        worst_subtopics_s = []
        for subtopic in worst_subtopics:
            worst_subtopics_s.append(subtopic[0])
        print(f"DEBUG: Worst subtopics - {worst_subtopics_s}")

        # get no of questions attempted this week
        no_questions = get_no_of_questions_attempted_this_week(student_user)
        print(f"DEBUG: Number of questions attempted this week - {no_questions}")
    else:
        best_subtopics_s = []
        worst_subtopics_s = []
        no_questions = 0

    return render(request, 'parent_progress_page.html',
                  {'student': student,
                   'best_subtopics': best_subtopics_s,
                   'worst_subtopics': worst_subtopics_s,
                   'no_questions': no_questions})

@login_required
@parent_user
def parent_topic_progress(request, student_id):
    student = Student.objects.get(id=student_id)
    chart = get_topic_progress(student)
    return render(request, 'parent_progress_heatmap.html',
                  {'chart': chart,
                  'student': student})

@login_required
@parent_user
def parent_subtopic_progress(request, student_id):
    student = Student.objects.get(id=student_id)
    topic_groups = get_subtopic_progress(student)
    return render(request, 'parent_subtopic_progress.html',
                  {'topic_groups': topic_groups,
                  'student': student})

@login_required
@teacher_user
def teacher_progress_overview(request):
    teacher_user = request.user
    username = teacher_user.username
    teacher = Teacher.objects.get(username=username)

    class_teachers = ClassTeacher.objects.filter(teacher_id=teacher)
    print(f"DEBUG: Class teachers retrieved - {class_teachers}")
    classes = []
    for class_teacher in class_teachers:
        classes.append(class_teacher.school_class_id)

    return render(request, 'teacher_progress_overview.html',
                  {'classes': classes})

@login_required
@teacher_user
def teacher_progress_page(request, school_class_id):
    school_class = SchoolClass.objects.get(pk=school_class_id)

    return render(request, 'teacher_progress_page.html',
                  {'school_class': school_class})

@login_required
@teacher_user
def teacher_topic_progress(request, school_class_id):
    school_class = SchoolClass.objects.get(pk=school_class_id)
    students = Student.objects.filter(school_class=school_class)
    chart = get_class_topic_progress(students)

    return render(request, 'teacher_topic_progress.html',
                  {'chart': chart, 'school_class': school_class})

@login_required
@teacher_user
def teacher_subtopic_progress(request, school_class_id):
    school_class = SchoolClass.objects.get(pk=school_class_id)
    students = Student.objects.filter(school_class=school_class)
    topic_groups = get_class_subtopic_progress(students)
    return render(request, 'teacher_subtopic_progress.html',
                  {'topic_groups': topic_groups, 'school_class': school_class})













