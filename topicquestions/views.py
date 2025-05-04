
from learning.forms import QuestionForm, AnswerForm
from learning.models import Topic, Subtopic, QuestionAttempt
from django.shortcuts import render, redirect
from topicquestions.generate_questions import QuestionManager
from django.utils import timezone
from users.models import Student
from django.contrib.auth.decorators import login_required
from mathsadventures.decorators import student_user
from adaptivequestions.views import validate_answer

@login_required
@student_user
def generate_question(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            if "subtopics_queue" not in request.session or len(request.session['subtopics_queue']) == 0:
                subtopics = form.cleaned_data['subtopics']
                if not subtopics:
                    return redirect('student_dashboard')

                request.session['subtopics_queue'] = subtopics
                request.session['current_index'] = 0

            subtopics_queue = request.session.get('subtopics_queue', [])
            current_index = request.session.get('current_index', 0)

            if not subtopics_queue:
                return redirect('student_dashboard')

            if current_index >= len(subtopics_queue):
                del request.session['subtopics_queue']
                del request.session['current_index']
                return redirect('student_dashboard')

            current_subtopic = subtopics_queue[current_index]
            question_manager = QuestionManager(current_subtopic)
            filled_question, correct_answer = question_manager.get_question()

            student = request.user
            subtopic = Subtopic.objects.get(subtopic_name=current_subtopic)
            question_attempt = QuestionAttempt.objects.create(
                student_id=student,
                subtopic_name=subtopic,
                filled_question=filled_question,
                correct_answer=correct_answer,
                attempt_date=timezone.now(),
                question_type = 'Topical'
            )
            question_attempt.save()

            next_index = current_index + 1
            if next_index >= len(subtopics_queue):
                next_index = 0

            request.session['current_index'] = next_index

            return render(request, 'question_display.html', {
                'question': filled_question,
                'question_attempt_id': question_attempt.attempt_id,
                'form': AnswerForm(),
            })
        else:
            print("Form is invalid. Errors:", form.errors)
    else:
        form = QuestionForm()

    return render(request, 'question_form.html', {'form': form})

@login_required
@student_user
def answer_question(request, attempt_id):
    try:
        question_attempt = QuestionAttempt.objects.get(pk=attempt_id)
    except QuestionAttempt.DoesNotExist:
        return redirect('generate_question')

    if request.method == 'POST':
        user_answer = request.POST['answer']

        is_correct = validate_answer(user_answer, question_attempt.correct_answer)

        question_attempt.user_answer = user_answer
        question_attempt.correct = is_correct

        question_attempt.save()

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

        feedback = "Correct!" if is_correct else f"Incorrect. The correct answer was {question_attempt.correct_answer}"
        request.session['feedback'] = feedback
        request.session['last_question_id'] = question_attempt.pk
        return redirect('feedback')

    return redirect('generate_question')

@login_required
@student_user
def feedback(request):
    feedback = request.session.get('feedback', '')
    last_question_id = request.session.get('last_question_id', None)

    if not last_question_id:
        return redirect('generate_question')

    question_attempt = QuestionAttempt.objects.get(pk=last_question_id)

    user_answer = question_attempt.user_answer
    correct_answer = question_attempt.correct_answer
    is_correct = question_attempt.correct

    print(f"User Answer: {user_answer}, Correct Answer: {correct_answer}")

    if request.method == 'POST':
        if 'quit' in request.POST:
            del request.session['subtopics_queue']
            del request.session['current_index']
            return redirect('student_dashboard')

        if 'continue' in request.POST:
            subtopics_queue = request.session.get('subtopics_queue', [])
            current_index = request.session.get('current_index', 0)

            if not subtopics_queue:
                return redirect('question_form')

            current_subtopic = subtopics_queue[current_index]

            subtopic = Subtopic.objects.get(subtopic_name=current_subtopic)

            student = request.user

            question_manager = QuestionManager(current_subtopic)
            filled_question, correct_answer = question_manager.get_question()
            new_attempt = QuestionAttempt.objects.create(
                    student_id=student,
                    subtopic_name=subtopic,
                    filled_question=filled_question,
                    correct_answer=correct_answer
                )
            new_attempt.save()

            request.session['current_index'] = (current_index + 1) % len(subtopics_queue)

            return render(request, 'question_display.html', {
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

@login_required
@student_user
def question_form(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            subtopic = form.cleaned_data['subtopic']
    else:
        form = QuestionForm()

    return render(request, 'question_form.html', {'form': form})
