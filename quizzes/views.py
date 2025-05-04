from datetime import timezone
from adaptivequestions.views import validate_answer
from numpy.ma.extras import average

from learning.forms import AnswerForm
from learning.forms import QuizForm, QuizQuestionForm
from learning.models import Subtopic, QuestionAttempt, Quiz, QuizQuestion, StudentQuiz
from django.shortcuts import render, redirect
from django.utils.timezone import now
from topicquestions.generate_questions import QuestionManager
from users.models import Student, Teacher, ClassTeacher, SchoolClass, CustomUser
from django.utils import timezone
from datetime import date
from django.contrib.auth.decorators import login_required
from mathsadventures.decorators import teacher_user, student_user

#teacher pages
@login_required
@teacher_user
def teacher_quiz_overview(request):
    return render(request, 'teacher_quiz_overview.html')

#task assignment
@login_required
@teacher_user
def create_quiz(request):
    username = request.user.username
    teacher = Teacher.objects.get(username=username)
    classes = SchoolClass.objects.filter(
        school_class_id__in=ClassTeacher.objects.filter(teacher_id=teacher.teacher_id).values_list(
            'school_class_id__school_class_id', flat=True)
    )

    if request.method == 'POST':
        form = QuizForm(request.POST, school_classes=classes)
        if form.is_valid():
            quiz_name = form.cleaned_data['quiz_name']
            school_class = form.cleaned_data['school_class']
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
            return redirect('create_quiz_questions', quiz_id=quiz.quiz_id)
    else:
        form = QuizForm(school_classes=classes)
    return render(request, 'create_quiz.html', {'form': form})

@login_required
@teacher_user
def create_quiz_questions(request, quiz_id):
    quiz = Quiz.objects.get(pk=quiz_id)

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'continue' or action == 'quit':
            form = QuizQuestionForm(request.POST)

            if form.is_valid():
                subtopics = request.POST.getlist('subtopics')  # Get the list of selected subtopics
                number_of_questions = form.cleaned_data[
                    'number_of_questions']  # Get the number of questions to be generated

                # choose how many questions to assign to each subtopic
                num_subtopics = len(subtopics)
                min_questions = number_of_questions // num_subtopics  # min no of questions per subtopic
                extra_questions = number_of_questions % num_subtopics  # extra questions

                number_of_students = (Student.objects.filter(school_class=quiz.school_class)).count()
                students = Student.objects.filter(school_class=quiz.school_class)

                # current question number based on existing quiz questions
                current_question_number = quiz.num_questions

                # create questions per subtopic
                for i in range(num_subtopics):
                    subtopic_name = subtopics[i]
                    subtopic = Subtopic.objects.get(subtopic_name=subtopic_name)

                    # assign correct no of questions for subtopic
                    if i < extra_questions:
                        num_questions_subtopic = min_questions + 1
                    else:
                        num_questions_subtopic = min_questions

                    for j in range(num_questions_subtopic):
                        question_manager = QuestionManager(
                            subtopic_name)
                        filled_question, correct_answer = question_manager.get_question()

                        # create questionattempt for each student for each subtopic question
                        for student in students:
                            question_attempt = QuestionAttempt.objects.create(
                                student_id=student,
                                subtopic_name=subtopic,
                                filled_question=filled_question,
                                correct_answer=correct_answer,
                                question_type='Quiz'
                            )
                            question_attempt.save()

                            question_attempt = QuestionAttempt.objects.get(pk=question_attempt.attempt_id)

                            # create quiz question for each student
                            quiz_question = QuizQuestion.objects.create(
                                quiz_id=quiz,
                                question_attempt_id=question_attempt,
                                question_number=current_question_number + 1
                            )
                            quiz_question.save()

                        current_question_number += 1

                # quiz total number of question question no of last question
                quiz.num_questions = current_question_number
                quiz.save()

                #redirect after quiz creation finished
                if action == 'quit':
                    if quiz.num_questions == 0:
                        quiz.delete()  # delete quiz if no questions created
                    print("Redirecting to teacher dashboard")
                    return redirect('teacher_dashboard')
            else:
                print("QuizQuestionForm is invalid. Errors:", form.errors)
    else:
        form = QuizQuestionForm()
    return render(request, 'create_quiz_questions.html', {'form': form, 'quiz_id': quiz_id})

@login_required
@teacher_user
def teacher_view_quizzes(request):
    quizzes = Quiz.objects.filter(teacher=request.user)
    for quiz in quizzes:
        if quiz.num_questions == 0:
            quiz.delete()
    today = timezone.now().date()
    current_quizzes = quizzes.filter(due_date__gte=today)
    past_quizzes = quizzes.filter(due_date__lt=today)

    return render(request, 'teacher_view_quizzes.html', {
        'current_quizzes': current_quizzes,
        'past_quizzes': past_quizzes,
    })

@login_required
@teacher_user
def teacher_delete_quiz(request, quiz_id):
    quiz = Quiz.objects.get(pk=quiz_id)
    quiz_questions = QuizQuestion.objects.filter(quiz_id=quiz)
    for quiz_question in quiz_questions:
        question_attempt = quiz_question.question_attempt_id
        question_attempt.delete()
    StudentQuiz.objects.filter(quiz_id=quiz).delete()
    quiz.delete()
    return redirect('teacher_view_quizzes')

@login_required
@teacher_user
def teacher_view_quiz_progress(request, quiz_id):
    quiz = Quiz.objects.get(pk=quiz_id)
    students = Student.objects.filter(school_class=quiz.school_class)
    num_questions = quiz.num_questions
    due_date = quiz.due_date
    student_progress = []
    tot_correct = 0

    for student in students:
        student_id = student.student_id
        name = student.first_name
        student_user = CustomUser.objects.get(username=student.username)
        student_quiz = StudentQuiz.objects.get(student_id=student, quiz_id=quiz)
        finished = False
        completed_questions = QuizQuestion.objects.filter(quiz_id=quiz.quiz_id, question_attempt_id__student_id=student, question_attempt_id__user_answer__isnull=False).count()
        correct_questions = QuizQuestion.objects.filter(quiz_id=quiz.quiz_id, question_attempt_id__student_id=student, question_attempt_id__correct=True).count()
        tot_correct += correct_questions
        if num_questions == completed_questions:
            finished = True
        score = str(correct_questions)+"/"+str(num_questions)
        try:
            if due_date >= student_quiz.attempt_date.date():
                late = False
            else:
                late = True
        except:
            if due_date >= now().date():
                late = False
            else:
                late = True

        correct_answers = QuizQuestion.objects.filter(quiz_id=quiz.quiz_id, question_attempt_id__student_id=student, question_attempt_id__correct=True).count()
        student_progress.append({
            'name': name,
            'finished': finished,
            'late': late,
            'score': score,
            'student_id': student_id,
        })
    tot_students = len(students)
    average_correct = round(tot_correct / tot_students) if tot_students > 0 else 0
    average_score = str(average_correct)+"/"+str(num_questions)

    return render(request, 'teacher_view_quiz_progress.html', {
        'quiz': quiz,
        'student_progress': student_progress,
        'average_score': average_score,
    })

@login_required
@teacher_user
def teacher_view_student_quiz_progress(request, quiz_id, student_id):
    quiz = Quiz.objects.get(pk=quiz_id)
    student = Student.objects.get(pk=student_id)
    student_quiz = StudentQuiz.objects.get(student_id=student, quiz_id=quiz)
    quiz_questions = QuizQuestion.objects.filter(quiz_id=quiz)
    student_progress = []
    question_no = 0
    for quiz_question in quiz_questions:
        question_attempt = quiz_question.question_attempt_id
        if question_attempt.student_id_id == student.id:

            question_no += 1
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
                'is_correct': is_correct,
                'question_number': question_no

            })
    return render(request, 'teacher_view_student_quiz_progress.html', {
        'quiz': quiz,
        'student': student,
        'student_progress': student_progress})

################# student views ######################
@login_required
@student_user
def student_view_quizzes(request):
    student_quizzes = StudentQuiz.objects.filter(student_id=request.user).select_related('quiz_id')
    quizzes = []

    for student_quiz in student_quizzes:
        quiz = student_quiz.quiz_id
        quiz_questions = QuizQuestion.objects.filter(quiz_id=quiz)
        attempts = [qq.question_attempt_id for qq in quiz_questions if qq.question_attempt_id.student_id == request.user]
        completed = all(attempt.user_answer is not None for attempt in attempts)

        quizzes.append({
            'quiz': quiz,
            'is_completed': completed,
            'due_date': quiz.due_date,
        })

    return render(request, 'student_view_quizzes.html', {'quizzes': quizzes, 'today': date.today()})

@login_required
@student_user
def student_attempt_quiz(request, quiz_id):
    quiz = Quiz.objects.get(pk=quiz_id)
    student_quiz = StudentQuiz.objects.get(student_id=request.user, quiz_id=quiz)
    quiz_questions = QuizQuestion.objects.filter(quiz_id=quiz)

    completed = all(
        qq.question_attempt_id.user_answer is not None and
        qq.question_attempt_id.student_id == request.user
        for qq in quiz_questions
    )

    if request.method == 'POST':
        if completed:
            return redirect('student_quiz_feedback', quiz_id=quiz_id)
        else:
            next_qn_number = quiz_questions.filter(
                question_attempt_id__student_id=request.user,
                question_attempt_id__user_answer__isnull=True
            ).order_by('question_number').first().question_number
            return redirect('student_attempt_quiz_question', quiz_id=quiz_id, question_number=next_qn_number)

    # GET shouldn't be used to access this directly; redirect back
    return redirect('student_view_quizzes')

@login_required
@student_user
def student_attempt_quiz_question(request, quiz_id, question_number):
    quiz = Quiz.objects.get(pk=quiz_id)
    student_quiz = StudentQuiz.objects.get(student_id=request.user, quiz_id=quiz)
    unanswered_questions = QuizQuestion.objects.filter(
        quiz_id=quiz_id,
        question_attempt_id__student_id=request.user,
        question_attempt_id__user_answer__isnull=True
    ).order_by('question_number')

    if not unanswered_questions.exists():
        if student_quiz.attempt_date is None:
            student_quiz.attempt_date = now()
            student_quiz.save()
        return redirect('student_quiz_feedback', quiz_id=quiz.quiz_id)

    current_question = unanswered_questions.first()
    question_attempt = unanswered_questions.first().question_attempt_id

    if request.method == 'POST':
        form = AnswerForm(request.POST)
        if form.is_valid():
            user_answer = request.POST['answer']
            is_correct = validate_answer(user_answer, question_attempt.correct_answer)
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

@login_required
@student_user
def student_quiz_feedback(request, quiz_id):
    quiz = Quiz.objects.get(pk=quiz_id)
    student_quiz = StudentQuiz.objects.get(student_id=request.user, quiz_id=quiz)
    quiz_questions = QuizQuestion.objects.filter(quiz_id=quiz)
    student_progress = []
    question_number = 0
    score = 0
    total = 0

    for quiz_question in quiz_questions:
        question_attempt = quiz_question.question_attempt_id
        if question_attempt.student_id == request.user:
            question_number+=1
            filled_question = question_attempt.filled_question
            correct_answer = question_attempt.correct_answer
            user_answer = question_attempt.user_answer
            is_correct = question_attempt.correct
            total += 1
            if is_correct:
                score += 1
            student_progress.append({
                'filled_question': filled_question,
                'correct_answer': correct_answer,
                'user_answer': user_answer,
                'is_correct': is_correct,
                'number':question_number

            })
    student_score = str(score) + "/" + str(total)

    return render(request, 'student_quiz_feedback.html', {
        'quiz': quiz,
        'student_progress': student_progress,
        'student_score': student_score
         })

