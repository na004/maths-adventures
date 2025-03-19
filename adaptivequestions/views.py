
from learning.forms import AnswerForm
from learning.models import Subtopic, QuestionAttempt, StudentSubtopicProgress, \
    get_subtopics_to_review
from django.shortcuts import render, redirect, get_object_or_404
from time import time
from topicquestions.generate_questions import QuestionManager
from datetime import date, datetime
from users.models import Student
import random


def get_subtopics_review(request):
    last_categorised_date = request.session.get('last_categorised_date', None)
    my_date = date.today()
    today_date = my_date.isoformat()

    if last_categorised_date != today_date:
        student = get_object_or_404(Student, id=request.user.id)
        to_review = get_subtopics_to_review(student)

        unique_subtopics = []
        for subtopic in to_review:
            if len(unique_subtopics) >= 10:
                break
            if subtopic["subtopic_name"] not in unique_subtopics:
                unique_subtopics.append(str(subtopic["subtopic_name"]))

        subtopics_to_review = unique_subtopics * 3

        random.shuffle(subtopics_to_review)

        print(f"Shuffled Subtopics to review (30 total): {subtopics_to_review}")

        request.session['subtopics_to_review'] = subtopics_to_review
        request.session['subtopics_to_return'] = subtopics_to_review
        request.session['current_subtopic_index'] = 0

        request.session['last_categorised_date'] = today_date

    return redirect('attempt_adaptive_questions')

def attempt_adaptive_questions(request):
    subtopics_to_review = request.session.get('subtopics_to_review', [])
    print(f"Subtopics to review: {subtopics_to_review}")
    current_index = request.session.get('current_subtopic_index', 0)

    if not subtopics_to_review:
        print("line 608")
        return redirect('student_dashboard')

    current_subtopic = subtopics_to_review[current_index]

    student = request.user
    try:
        subtopic = get_object_or_404(Subtopic, subtopic_name=current_subtopic)
    except:
        print("line 612")
        return redirect('student_dashboard')

    question_manager = QuestionManager(current_subtopic)
    filled_question, correct_answer = question_manager.get_question()

    question_attempt = QuestionAttempt.objects.create(
        student_id=student,
        subtopic_name=subtopic,
        filled_question=filled_question,
        correct_answer=correct_answer,
        question_type='Adaptive'
    )
    question_attempt.save()

    start_time = time()
    request.session['start_time'] = start_time

    subtopics_to_review.pop(0)
    request.session['subtopics_to_review'] = subtopics_to_review

    return render(request, 'adaptive_question_display.html', {
        'question': filled_question,
        'question_attempt_id': question_attempt.attempt_id,
        'form': AnswerForm(),
    })

def adaptive_answer_question(request, attempt_id):
    start_time = request.session.get('start_time', time())
    time_taken = time() - start_time
    try:
        question_attempt = QuestionAttempt.objects.get(pk=attempt_id)
    except QuestionAttempt.DoesNotExist:
        return redirect('get_subtopics_to_review')

    if request.method == 'POST':
        user_answer = request.POST['answer']
        is_correct = question_attempt.validate_answer(user_answer, question_attempt.correct_answer)

        question_attempt.user_answer = user_answer
        question_attempt.correct = is_correct

        question_attempt.time_taken = time_taken
        question_attempt.save()

        feedback = "Correct!" if is_correct else f"Incorrect. The correct answer was {question_attempt.correct_answer}"
        request.session['feedback'] = feedback
        request.session['last_question_id'] = question_attempt.pk

        subtopics_to_review = request.session.get('subtopics_to_review', [])

        return redirect('adaptive_feedback')
    return redirect('attempt_adaptive_questions')

def adaptive_feedback(request):
    feedback = request.session.get('feedback', '')
    last_question_id = request.session.get('last_question_id', None)

    if not last_question_id:
        return redirect('get_subtopics_to_review')

    question_attempt = QuestionAttempt.objects.get(pk=last_question_id)

    user_answer = question_attempt.user_answer
    correct_answer = question_attempt.correct_answer
    is_correct = question_attempt.correct

    print("What's going on ?")
    print(f"Subtopic: {question_attempt.subtopic_name}")
    print(f"Correct: {is_correct}")
    print("Time taken: ", question_attempt.time_taken)

    print("list of subtopics to review")
    print(request.session.get('subtopics_to_review', []))

    subtopic = get_object_or_404(Subtopic, subtopic_name=question_attempt.subtopic_name)
    print(subtopic)
    student = request.user

    try:
        student_progress = StudentSubtopicProgress.objects.get(student_id=student, subtopic_name=subtopic)
    except StudentSubtopicProgress.DoesNotExist:
        print("student subtopic progress does not exist ")
        pass
    student_progress = StudentSubtopicProgress.objects.get(student_id=student, subtopic_name=subtopic)
    print(f"Student Progress: {student_progress.subtopic_name}")
    student_progress.last_reviewed = datetime.now()
    student_progress.set_ease_factor(is_correct, question_attempt.time_taken)
    student_progress.set_review_interval()
    student_progress.save()

    if request.method == 'POST':
        if 'quit' in request.POST:
            subtopics_to_review = request.session.get('subtopics_to_review', [])

            if len(subtopics_to_review)==0:
                del request.session['subtopics_to_review']
                del request.session['current_subtopic_index']
                del request.session['start_time']
            print("Completed")
            print("line 690")
            return redirect('student_dashboard')

        if 'continue' in request.POST:
            subtopics_to_review = request.session.get('subtopics_to_review', [])
            current_index = request.session.get('current_subtopic_index', 0)

            if not subtopics_to_review:
                print("line 698")
                return redirect('student_dashboard')  # Or show a message like "You have completed today's questions"

            # Get the current subtopic from the session
            current_subtopic = subtopics_to_review[current_index]

            student = request.user
            try:
                subtopic = get_object_or_404(Subtopic, subtopic_name=current_subtopic)
            except:
                print("line 708")
                return redirect('student_dashboard')

            question_manager = QuestionManager(current_subtopic)
            filled_question, correct_answer = question_manager.get_question()

            new_attempt = QuestionAttempt.objects.create(
                student_id=student,
                subtopic_name=subtopic,
                filled_question=filled_question,
                correct_answer=correct_answer,
                question_type='Adaptive'
            )
            new_attempt.save()

            start_time = time()
            request.session['start_time'] = start_time

            subtopics_to_review.pop(0)
            request.session['subtopics_to_review'] = subtopics_to_review

            return render(request, 'adaptive_question_display.html', {
                'question': filled_question,
                'question_attempt_id': new_attempt.attempt_id,
                'form': AnswerForm(),
            })

    return render(request, 'feedback.html', {
        'feedback': feedback,
        'question': question_attempt.filled_question,
        'user_answer': user_answer,
        'correct_answer': correct_answer,
        'is_correct': is_correct,
    })


