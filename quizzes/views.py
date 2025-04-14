from learning.forms import AnswerForm, QuizForm, QuizQuestionForm
from learning.models import Subtopic, QuestionAttempt, Quiz, QuizQuestion, StudentQuiz
from django.shortcuts import render, redirect
from django.utils.timezone import now
from topicquestions.generate_questions import QuestionManager
from users.models import Student


# Create your views here.

#task assignment
def create_quiz(request):
    if request.method == 'POST':
        form = QuizForm(request.POST)
        if form.is_valid():
            quiz_name = form.cleaned_data['quiz_name']
            school_class = form.cleaned_data['school_class']
            teacher = request.user
            due_date = form.cleaned_data['due_date']
            quiz = Quiz.objects.create(
                quiz_name=quiz_name,
                school_class=school_class,
                teacher=teacher,
                due_date=due_date,
            )
            quiz.save()

            students = Student.objects.filter(school_class=quiz.school_class)

            quiz = Quiz.objects.get(pk=quiz.quiz_id)

            for student in students:
                student_quiz = StudentQuiz.objects.create(
                    student_id=student,
                    quiz_id=quiz
                )
                student_quiz.save()
            print("Quiz created")
            return redirect('create_quiz_questions', quiz_id=quiz.quiz_id)
    else:
        form = QuizForm()
    return render(request, 'create_quiz.html', {'form': form})

def create_quiz_questions(request, quiz_id):
    quiz = Quiz.objects.get(pk=quiz_id)
    quiz_id = quiz.quiz_id
    print("Quiz ID:", quiz_id)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'continue' or action == 'quit' :
            form = QuizQuestionForm(request.POST)
            if form.is_valid():
                subtopics = request.POST.getlist('subtopics')
                number_of_questions = form.cleaned_data['number_of_questions']
                quiz_id = quiz.quiz_id

                num_subtopics = len(subtopics)
                min_questions = number_of_questions // num_subtopics
                extra_questions = number_of_questions % num_subtopics

                number_of_students = (Student.objects.filter(school_class=quiz.school_class)).count()
                students = Student.objects.filter(school_class=quiz.school_class)

                for i in range(num_subtopics):
                    subtopic_name = subtopics[i]
                    subtopic = Subtopic.objects.get(subtopic_name=subtopic_name)

                    if i < extra_questions:
                        num_questions_subtopic = min_questions + 1
                    else:
                        num_questions_subtopic = min_questions

                    for i in range(num_questions_subtopic):
                        question_manager = QuestionManager(subtopic_name)
                        filled_question, correct_answer = question_manager.get_question()

                        for student in students:
                            question_attempt = QuestionAttempt.objects.create(
                                student_id=student,
                                subtopic_name=subtopic,
                                filled_question=filled_question,
                                correct_answer=correct_answer,
                                question_type = 'Quiz'
                            )
                            question_attempt.save()

                            question_attempt = QuestionAttempt.objects.get(pk=question_attempt.attempt_id)

                            quiz_question = QuizQuestion.objects.create(
                                quiz_id=quiz,
                                question_attempt_id= question_attempt,
                                question_number=i+1+quiz.num_questions
                            )
                            quiz_question.save()
                            quiz.num_questions += 1
                print("initial number of questions:", quiz.num_questions)
                quiz.save()
                if action == 'quit':
                    if quiz.num_questions == 0:
                        quiz.delete()
                    print("Redirecting to teacher dashboard")
                    return redirect('teacher_dashboard')
            else:
                print("QuizQuestionForm is invalid. Errors:", form.errors)
    else:
        form = QuizQuestionForm()
    return render(request, 'create_quiz_questions.html', {'form': form, 'quiz_id': quiz_id})

def teacher_view_quizzes(request):
    quizzes = Quiz.objects.filter(teacher=request.user)
    for quiz in quizzes:
        if quiz.num_questions == 0:
            quiz.delete()
    for quiz in quizzes:
        print(f"Quiz ID: {quiz.quiz_id}")
    return render(request, 'teacher_view_quizzes.html', {'quizzes': quizzes})

def teacher_view_quiz_progress(request, quiz_id):
    quiz = Quiz.objects.get(pk=quiz_id)
    students = Student.objects.filter(school_class=quiz.school_class)

    student_progress = []
    for student in students:
        completed_questions = QuizQuestion.objects.filter(quiz_id=quiz.quiz_id, question_attempt_id__student_id=student, question_attempt_id__user_answer__isnull=False).count()
        correct_answers = QuizQuestion.objects.filter(quiz_id=quiz.quiz_id, question_attempt_id__student_id=student, question_attempt_id__correct=True).count()
        student_progress.append({
            'student': student,
            'completed_questions': completed_questions,
            'correct_answers': correct_answers
        })

    return render(request, 'teacher_view_quiz_progress.html', {
        'quiz': quiz,
        'total_questions': quiz.num_questions,
        'student_progress': student_progress
    })

def student_view_quizzes(request):
    student_quizzes = StudentQuiz.objects.filter(student_id=request.user)

    quizzes = []
    for quiz in student_quizzes:
        quizzes.append(quiz.quiz_id)
    print("View quiz")
    return render(request, 'student_view_quizzes.html', {'quizzes': quizzes})

def student_attempt_quiz(request, quiz_id):
    #didn't filter by student anywhere in this view
    quiz = Quiz.objects.get(pk=quiz_id)
    student_quiz = StudentQuiz.objects.get(student_id=request.user, quiz_id=quiz)
    quiz_id = quiz.quiz_id
    quiz_questions = QuizQuestion.objects.filter(quiz_id= quiz_id)
    question_attempts = []
    question_progress = []
    for quiz_question in quiz_questions:
        question_attempt = quiz_question.question_attempt_id
        if question_attempt.student_id == request.user:
            question_attempts.append(question_attempt)
            question_progress.append({
                'question_number': quiz_question.question_number,
                'filled_question': question_attempt.filled_question,
                'is_attempted' : question_attempt.user_answer is not None,
                'is_correct': question_attempt.correct
            })
    total_questions = quiz.num_questions
    completed_questions = len(question_attempts)
    is_completed = False
    if completed_questions == total_questions:
        is_completed = True
    print(f"Quiz: {quiz}, Questions: {question_attempts}")
    if request.method == 'POST':
        if 'start' in request.POST or 'continue' in request.POST:
            if not is_completed:
                return redirect('student_attempt_quiz_question', quiz_id=quiz.quiz_id, question_number=completed_questions+1)

            return redirect('student_quiz_feedback', quiz_id=quiz.quiz_id)

    return render(request, 'student_attempt_quiz.html', {
        'quiz': quiz,
        'questions': question_progress,
    })

def student_attempt_quiz_question(request, quiz_id, question_number):
    quiz = Quiz.objects.get(pk=quiz_id)
    student_quiz = StudentQuiz.objects.get(student_id=request.user, quiz_id=quiz)
    unanswered_questions = QuizQuestion.objects.filter(
        quiz_id=quiz_id,
        question_attempt_id__student_id=request.user,
        question_attempt_id__user_answer__isnull=True
    ).order_by('question_number')

    if not unanswered_questions.exists():
        return redirect('student_quiz_feedback', quiz_id=quiz.quiz_id)

    current_question = unanswered_questions.first()
    question_attempt = unanswered_questions.first().question_attempt_id

    if request.method == 'POST':
        form = AnswerForm(request.POST)
        if form.is_valid():
            user_answer = request.POST['answer']
            is_correct = question_attempt.validate_answer(user_answer, question_attempt.correct_answer)
            question_attempt.user_answer = user_answer
            question_attempt.correct = is_correct
            question_attempt.attempt_date = now()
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

            return redirect('student_attempt_quiz_question', quiz_id=quiz.quiz_id, question_number=question_number + 1)

    return render(request, 'quiz_question_display.html', {
        'quiz': quiz,
        'question': question_attempt.filled_question,
        'question_number': current_question.question_number,
        'form': AnswerForm(),
    })

def student_quiz_feedback(request, quiz_id):
    quiz = Quiz.objects.get(pk=quiz_id)
    student_quiz = StudentQuiz.objects.get(student_id=request.user, quiz_id=quiz)
    quiz_questions = QuizQuestion.objects.filter(quiz_id=quiz)
    student_progress = []
    for quiz_question in quiz_questions:
        question_attempt = quiz_question.question_attempt_id
        if question_attempt.student_id == request.user:
            filled_question = question_attempt.filled_question
            correct_answer = question_attempt.correct_answer
            user_answer = question_attempt.user_answer
            is_correct = question_attempt.correct

            if is_correct:
                student_quiz.score = student_quiz.score + 1

            student_progress.append({
                'filled_question': filled_question,
                'correct_answer': correct_answer,
                'user_answer': user_answer,
                'is_correct': is_correct

            })
    return render(request, 'student_quiz_feedback.html', {
        'quiz': quiz,
        'student_progress': student_progress})

