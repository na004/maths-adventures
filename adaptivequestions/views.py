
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

def calculate_daily_limit(student_id):
    year_group = int(student_id.year_group)
    if 1 <= year_group <= 3:
        return 15
    elif 4 <= year_group <= 6:
        return 25

def check_subtopics_progress_exists(student_id):
    try:
        StudentSubtopicProgress.objects.filter(student_id=student_id)
        return True
    except StudentSubtopicProgress.DoesNotExist:
        return False

def create_subtopic_progress(student_id):
    print("6")
    subtopics = Subtopic.objects.exclude(subtopic_name="OtherSubtopic")
    for subtopic in subtopics:
        print("7")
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
        print("Creating subtopic progress for the student")
        create_subtopic_progress(student_id)
        subtopics = StudentSubtopicProgress.objects.filter(student_id=student_id).exclude(
            subtopic_name__subtopic_name="OtherSubtopic")

    print(subtopics)
    print("3")
    subtopics_queue = []
    for subtopic in subtopics:
        print("4")
        priority_score = subtopic.calculate_priority_score()
        print(f"Subtopic: {subtopic.subtopic_name}, Priority Score: {priority_score}")
        subtopic_name = subtopic.subtopic_name.subtopic_name
        heapq.heappush(subtopics_queue, (priority_score, subtopic_name))

    daily_limit = calculate_daily_limit(student_id)
    top_subtopics = heapq.nlargest(daily_limit, subtopics_queue, key=lambda x: x[0])

    daily_queue = [subtopic for _, subtopic in top_subtopics]
    print("5")

    return daily_queue

def adaptive_questions_page(request):
    student = request.user
    username = student.username
    student_id = Student.objects.get(username=username)

    try:
        print("Student daily queue found")
        student_daily_queue = StudentDailyQueue.objects.get(student_id=student_id)
    except StudentDailyQueue.DoesNotExist:
        print("Creating new student daily queue")
        student_daily_queue = StudentDailyQueue.objects.create(
            student_id=student_id,
            daily_queue=json.dumps([]),  # Initialize as an empty JSON array
            last_queued=None  # Ensure last_queued is set correctly
        )
        student_daily_queue.save()

    # Check if the queue is ready for today
    if student_daily_queue.last_queued is None or student_daily_queue.last_queued.date() < date.today():
        print("Creating new daily queue")
        student_daily_queue.last_queued = timezone.now()

        # Generate the daily queue (a list of subtopics or questions)
        daily_queue = create_daily_queue(student_id)
        student_daily_queue.daily_queue = json.dumps(daily_queue)  # Serialize the list to JSON
        student_daily_queue.save()
    else:
        print("Using existing daily queue")
        daily_queue = json.loads(student_daily_queue.daily_queue)  # Deserialize the JSON data into a Python object

    # If no questions are left for the day, show the "finished" page
    print(daily_queue)
    if len(daily_queue) == 0:
        print("No questions left for today")
        return render(request, 'adaptive_questions_finished.html')
    else:
        print("Questions available for today")
        # Otherwise, display the start button
        return render(request, 'adaptive_questions_page.html', {'start_button': True})
def adaptive_questions_finished(request):
    return render(request, 'adaptive_questions_finished.html')

def attempt_adaptive_question(request):
    student = request.user
    username = student.username
    student_id = Student.objects.get(username=username)

    # Get the student's daily queue
    student_daily_queue = StudentDailyQueue.objects.get(student_id=student_id)
    daily_queue = student_daily_queue.get_daily_queue()

    # If there are no questions left, redirect to the finished page
    if len(daily_queue) == 0:
        return redirect('adaptive_questions_finished')

    # Get the next subtopic to question the student on
    subtopic_name = daily_queue[0]
    subtopic = Subtopic.objects.get(subtopic_name=subtopic_name)

    # Get a question from the QuestionManager
    question_manager = QuestionManager(subtopic_name)
    filled_question, correct_answer = question_manager.get_question()
    form = AnswerForm()

    # Save the question attempt in the database
    question_attempt = QuestionAttempt.objects.create(
        student_id=student,
        subtopic_name=subtopic,
        filled_question=filled_question,
        correct_answer=correct_answer
    )
    question_attempt.save()

    # Update the queue by removing the completed question
    daily_queue = daily_queue[1:]
    student_daily_queue.set_daily_queue(daily_queue)

    return render(request, 'adaptive_question_display.html', {
        'question': filled_question,
        'question_attempt_id': question_attempt.attempt_id,
        'form': form
    })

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
            # Check if the answer is correct and update progress
            is_correct = (user_answer == question_attempt.correct_answer)
            question_attempt.correct = is_correct
            question_attempt.save()

            student_progress = StudentSubtopicProgress.objects.get(student_id=request.user, subtopic_name=question_attempt.subtopic_name)
            student_progress.update_subtopic_progress(is_correct)

            student = request.user
            username = student.username
            student = Student.objects.get(username=username)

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


def adaptive_questions_feedback(request, attempt_id):
    student = request.user
    username = student.username
    student_id = Student.objects.get(username=username)

    try:
        question_attempt = QuestionAttempt.objects.get(pk=attempt_id)
    except QuestionAttempt.DoesNotExist:
        return redirect('adaptive_questions_page')

    is_correct = question_attempt.correct
    user_answer = question_attempt.user_answer  # <- make sure this matches your model
    correct_answer = question_attempt.correct_answer
    question_text = question_attempt.filled_question

    feedback = f"Your answer is {'correct' if is_correct else 'incorrect'}."

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'continue':
            student_daily_queue = StudentDailyQueue.objects.get(student_id=student_id)
            daily_queue = json.loads(student_daily_queue.daily_queue)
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
