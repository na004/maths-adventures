
from learning.forms import AnswerForm
from learning.models import Subtopic, QuestionAttempt, StudentSubtopicProgress, StudentDailyQueue
from django.shortcuts import render, redirect, get_object_or_404
from time import time
from topicquestions.generate_questions import QuestionManager
from datetime import date, datetime
from users.models import Student
import random
import json

import heapq
from django.utils import timezone
from mathsadventures.decorators import student_user
from django.contrib.auth.decorators import login_required

from fractions import Fraction

def validate_answer(user_answer, correct_answer):
    try:
        user_value = float(Fraction(str(user_answer).strip()))
        correct_value = float(Fraction(str(correct_answer).strip()))
        return user_value == correct_value
    except (ValueError, ZeroDivisionError):
        return str(user_answer).strip().lower() == str(correct_answer).strip().lower()


def check_lower_subtopics(subtopic):# check if lower subtopics are mastered to at least 70%
    lower_mastered = True
    #lower year group subtopics
    lower_subtopics1 = Subtopic.objects.filter(
        topic_name=subtopic.topic_name,
        year_group__lt=subtopic.year_group,
    )
    # lower rank subtopics within year group
    lower_subtopics2 = Subtopic.objects.filter(
        topic_name=subtopic.topic_name,
        year_group=subtopic.year_group,
        rank__lt=subtopic.rank,
    )
    lower_subtopics = lower_subtopics1 | lower_subtopics2
    for subtopic in lower_subtopics:
        student_subtopic_progress = StudentSubtopicProgress.objects.get(
            student_id=subtopic.student_id,
            subtopic_name=subtopic,
        )
        accuracy = student_subtopic_progress.calculate_accuracy()
        if accuracy < 0.7:
            lower_mastered = False
            break
    return lower_mastered

LOWER_LIMIT = 15
UPPER_LIMIT = 25

def calculate_daily_limit(student_id):#max queue size
    year_group = int(student_id.year_group)
    if 1 <= year_group <= 3:
        return LOWER_LIMIT
    elif 4 <= year_group <= 6:
        return UPPER_LIMIT

def check_subtopics_progress_exists(student_id):
    try:
        StudentSubtopicProgress.objects.filter(student_id=student_id)
        return True
    except StudentSubtopicProgress.DoesNotExist:
        return False

def create_subtopic_progress(student_id):
    subtopics = Subtopic.objects.exclude(subtopic_name="OtherSubtopic")
    for subtopic in subtopics:
        student_progress = StudentSubtopicProgress.objects.create(
            student_id=student_id,
            subtopic_name=subtopic,
            total_attempts=0,
            correct_attempts=0,
            last_reviewed=None,
            streak=0
        )
        student_progress.save()

def create_daily_queue(student_id):
    subtopics = StudentSubtopicProgress.objects.filter(student_id=student_id).exclude(
        subtopic_name__subtopic_name="OtherSubtopic")

    if not subtopics.exists():
        create_subtopic_progress(student_id)
        subtopics = StudentSubtopicProgress.objects.filter(student_id=student_id).exclude(
            subtopic_name__subtopic_name="OtherSubtopic")

    subtopics_queue = []
    for subtopic in subtopics:
        if check_lower_subtopics:
            priority_score = subtopic.calculate_priority_score()
        else:
            priority_score = -1
        subtopic_name = subtopic.subtopic_name.subtopic_name
        heapq.heappush(subtopics_queue, (priority_score, subtopic_name))

    daily_limit = calculate_daily_limit(student_id)
    top_subtopics = heapq.nlargest(daily_limit, subtopics_queue, key=lambda x: x[0])

    daily_queue = []
    for score, subtopic in top_subtopics:
        if score <= 0:
            continue
        repeats = min(int(score // 4) + 1, 6) #max times same subtopic appears
        daily_queue.extend([subtopic] * repeats)
        print(f"{subtopic}: score={score:.2f}, repeats={repeats}")

    random.shuffle(daily_queue)
    daily_queue = daily_queue[:daily_limit]
    return daily_queue

@login_required
@student_user
def adaptive_questions_page(request):
    student = request.user
    username = student.username
    student_id = Student.objects.get(username=username)

    try:
        student_daily_queue = StudentDailyQueue.objects.get(student_id=student_id)
    except StudentDailyQueue.DoesNotExist:
        student_daily_queue = StudentDailyQueue.objects.create(
            student_id=student_id,
            daily_queue=json.dumps([]),
            last_queued=None
        )
        student_daily_queue.save()

    if student_daily_queue.last_queued is None or student_daily_queue.last_queued.date() < date.today():
        student_daily_queue.last_queued = timezone.now()

        daily_queue = create_daily_queue(student_id)
        student_daily_queue.daily_queue = json.dumps(daily_queue)
        student_daily_queue.save()
    else:
        print("Using existing daily queue")
        daily_queue = json.loads(student_daily_queue.daily_queue)

    if len(daily_queue) == 0:
        return render(request, 'adaptive_questions_finished.html')
    else:
        return render(request, 'adaptive_questions_page.html', {'start_button': True})


@login_required
@student_user
def adaptive_questions_finished(request):
    return render(request, 'adaptive_questions_finished.html')

@login_required
@student_user
def attempt_adaptive_question(request):
    student = request.user
    username = student.username
    student_id = Student.objects.get(username=username)

    student_daily_queue = StudentDailyQueue.objects.get(student_id=student_id)
    daily_queue = json.loads(student_daily_queue.daily_queue)

    if len(daily_queue) == 0:
        return redirect('adaptive_questions_finished')

    subtopic_name = daily_queue[0]
    subtopic = Subtopic.objects.get(subtopic_name=subtopic_name)

    question_manager = QuestionManager(subtopic_name)
    filled_question, correct_answer = question_manager.get_question()
    form = AnswerForm()

    question_attempt = QuestionAttempt.objects.create(
        student_id=student,
        subtopic_name=subtopic,
        filled_question=filled_question,
        correct_answer=correct_answer
    )
    question_attempt.save()

    return render(request, 'adaptive_question_display.html', {
        'question': filled_question,
        'question_attempt_id': question_attempt.attempt_id,
        'form': form
    })

@login_required
@student_user
def adaptive_answer_question(request, attempt_id):
    try:
        question_attempt = QuestionAttempt.objects.get(pk=attempt_id)
    except QuestionAttempt.DoesNotExist:
        return redirect('adaptive_questions_page')

    if request.method == 'POST':
        form = AnswerForm(request.POST)

        if form.is_valid():
            user_answer = form.cleaned_data['answer']
            question_attempt.user_answer = user_answer
            correct_answer = question_attempt.correct_answer

            is_correct = validate_answer(user_answer, correct_answer)
            question_attempt.correct = is_correct
            question_attempt.save()

            student_progress = StudentSubtopicProgress.objects.get(
                student_id=request.user,
                subtopic_name=question_attempt.subtopic_name
            )
            student_progress.update_subtopic_progress(is_correct)

            student = request.user
            student = Student.objects.get(username=student.username)

            if is_correct:
                student.total_points += 5
                student.net_points += 5
            else:
                student.total_points += 1
                student.net_points += 1
            student.save()

            return redirect('adaptive_questions_feedback', attempt_id=attempt_id)
    else:
        form = AnswerForm()

    return render(request, 'adaptive_question_display.html', {
        'question': question_attempt.filled_question,
        'question_attempt_id': question_attempt.attempt_id,
        'form': form,
    })


@login_required
@student_user
def adaptive_questions_feedback(request, attempt_id):
    student = request.user
    username = student.username
    student_id = Student.objects.get(username=username)

    try:
        question_attempt = QuestionAttempt.objects.get(pk=attempt_id)
    except QuestionAttempt.DoesNotExist:
        return redirect('adaptive_questions_page')

    is_correct = question_attempt.correct
    user_answer = question_attempt.user_answer
    correct_answer = question_attempt.correct_answer
    question_text = question_attempt.filled_question

    feedback = f"Your answer is {'correct' if is_correct else 'incorrect'}."

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'continue':
            student_daily_queue = StudentDailyQueue.objects.get(student_id=student_id)
            daily_queue = json.loads(student_daily_queue.daily_queue)

            if daily_queue:
                daily_queue = daily_queue[1:]
                student_daily_queue.daily_queue = json.dumps(daily_queue)
                student_daily_queue.save()

            if len(daily_queue) == 0:
                return render(request, 'adaptive_questions_finished.html')

            return redirect('attempt_adaptive_question')

        elif action == 'quit':
            return redirect('student_dashboard')

    return render(request, 'adaptive_questions_feedback.html', {
        'feedback': feedback,
        'question_text': question_text,
        'user_answer': user_answer,
        'correct_answer': correct_answer,
        'is_correct': is_correct,
        'continue_button': True,
    })
