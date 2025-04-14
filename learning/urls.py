
from django.urls import path
from . import views
from mathsadventures import views as maths_views
from adaptivequestions import views as adaptive_views
from topicquestions import views as topic_views
from quizzes import views as quiz_views
from progresstracking import views as progress_views
from users import views as user_views
from rewards import views as rewards_views


urlpatterns = [


    #path('see_avatar/', rewards_views.see_avatar, name='see_avatar'),
    #path('avatar_selection/', rewards_views.avatar_selection, name='avatar_selection'),
    #path('avatar_customisation/', rewards_views.avatar_customisation_view, name='avatar_customisation'),
    #path('buy_animal/', rewards_views.buy_animal, name='buy_animal'),
    #path('equip_animal/', rewards_views.equip_animal, name='equip_animal'),
    #path('buy_background/', rewards_views.buy_background, name='buy_background'),
    #path('equip_background/', rewards_views.equip_background, name='equip_background'),

    path('profile/', rewards_views.profile_view, name='profile'),



    # Topics and Questions
    path('progress/', progress_views.progress_page, name='progress_page'),
    #path('show_subtopic_progress/', progress_views.show_subtopic_progress, name='show_subtopic_progress'),
    path('show_topic_progress/', progress_views.show_topic_progress, name='show_topic_progress'),
    path('show_subtopic_progress/', progress_views.show_subtopic_progress, name='show_subtopic_progress'),


    path('leaderboard/', rewards_views.class_leaderboard, name='class_leaderboard'),
    path('choose_class_leaderboards/', rewards_views.choose_class_leaderboards, name='choose_class_leaderboards'),
    path('view_class_leaderboard/<int:school_class_id>/', rewards_views.view_class_leaderboard, name='view_class_leaderboard'),

    path('topics/', topic_views.topic_list, name='topic_list'),
    path('questions/generate/', topic_views.generate_question, name='generate_question'),
    path('questions/answer/<int:attempt_id>/', topic_views.answer_question, name='answer_question'),
    path('questions/feedback/', topic_views.feedback, name='feedback'),
    path('questions/form/', topic_views.question_form, name='question_form'),


    path('api/topics-and-subtopics/', topic_views.get_topics_and_subtopics, name='topics_and_subtopics'),


# Teacher Quiz Management
    path('teacher/quizzes/create/', quiz_views.create_quiz, name='create_quiz'),
    path('teacher/quizzes/<int:quiz_id>/questions/', quiz_views.create_quiz_questions, name='create_quiz_questions'),
    path('teacher/quizzes/', quiz_views.teacher_view_quizzes, name='teacher_view_quizzes'),
    path('teacher/quizzes/<int:quiz_id>/progress/', quiz_views.teacher_view_quiz_progress, name='teacher_view_quiz_progress'),


    # Student Quiz Management
    path('student/quizzes/', quiz_views.student_view_quizzes, name='student_view_quizzes'),
    path('student/quizzes/<int:quiz_id>/', quiz_views.student_attempt_quiz, name='student_attempt_quiz'),
    path('student/quizzes/<int:quiz_id>/question/<int:question_number>/',
         quiz_views.student_attempt_quiz_question, name='student_attempt_quiz_question'),
    path('student/quizzes/<int:quiz_id>/feedback/', quiz_views.student_quiz_feedback, name='student_quiz_feedback'),


    path('adaptive_questions_page/', adaptive_views.adaptive_questions_page, name='adaptive_questions_page'),
    path('adaptive_questions_feedback/', adaptive_views.adaptive_questions_feedback, name='adaptive_questions_feedback'),
    path('adaptive_questions_feedback/<int:attempt_id>/', adaptive_views.adaptive_questions_feedback, name='adaptive_questions_feedback'),
    path('adaptive_answer_question/<int:attempt_id>/', adaptive_views.adaptive_answer_question, name='adaptive_answer_question'),
    path('attempt_adaptive_question', adaptive_views.attempt_adaptive_question, name='attempt_adaptive_question'),


    path('student-dashboard/', maths_views.student_dashboard, name='student_dashboard')
]


