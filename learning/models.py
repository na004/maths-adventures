from django.db import models


# Create your models here.
from users.models import Student
from django.db import models
from django.contrib.auth import get_user_model
from django.utils.timezone import now
from django.utils import timezone
from django.db import models
import json
# Create your models here.
class Topic(models.Model):
    topic_name = models.CharField(max_length=100, primary_key=True)

    def __str__(self):
        return self.topic_name

class Subtopic(models.Model):
    subtopic_name = models.CharField(max_length=100, primary_key=True)
    subtopic_description = models.CharField(max_length=300)
    topic_name = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='subtopics')
    rank = models.IntegerField()
    year_group = models.IntegerField()

    def __str__(self):
        return self.subtopic_name

YEAR = [
        (0, 'Year 0'),
        (1, 'Year 1'),
        (2, 'Year 2'),
        (3, 'Year 3'),
        (4, 'Year 4'),
        (5, 'Year 5'),
        (6, 'Year 6')
    ]

QUESTION_TYPES = [
    ('Topical', 'Topical'),
    ('Quiz', 'Quiz'),
    ('Adaptive', 'Adaptive')
]

class QuestionAttempt(models.Model):
    attempt_id = models.BigAutoField(primary_key=True)
    student_id = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    filled_question = models.CharField(max_length=200, null=True)
    correct_answer = models.CharField(max_length=200, null=True)
    subtopic_name = models.ForeignKey(Subtopic, on_delete=models.CASCADE)
    user_answer = models.CharField(max_length=200, null=True)
    correct = models.BooleanField(default=False)
    time_taken = models.FloatField(null=True, blank=True)
    attempt_date = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    question_type = models.CharField(choices=QUESTION_TYPES, max_length=100, null=True)

    def __str__(self):
        return f'{self.student_id} - {self.filled_question}'

    def validate_answer(self, user_answer, correct_answer):
        try:
            return float(user_answer) == float(correct_answer)
        except ValueError:#if string
            return str(user_answer).strip().lower() == str(correct_answer).strip().lower()

#task assignment

class Quiz(models.Model):
    quiz_id = models.BigAutoField(primary_key=True)
    quiz_name = models.CharField(max_length=100)
    school_class = models.ForeignKey('users.SchoolClass', on_delete=models.CASCADE)
    teacher = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    set_date = models.DateField(default=now)
    due_date = models.DateField()
    num_questions = models.IntegerField(default=0)

class StudentQuiz(models.Model):
    student_id = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    quiz_id = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    score = models.IntegerField(default=0)
    attempt_date = models.DateTimeField(null=True, blank=True)

class QuizQuestion(models.Model):
    quiz_question_id = models.BigAutoField(primary_key=True)
    question_attempt_id = models.ForeignKey(QuestionAttempt, on_delete=models.CASCADE)
    quiz_id = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    question_number = models.IntegerField()
    attempt_date = models.DateTimeField(auto_now_add=True, null=True, blank=True)

class StudentDailyQueue(models.Model):
    student_id = models.ForeignKey(Student, on_delete=models.CASCADE)
    last_queued = models.DateTimeField(null=True)
    daily_queue = models.JSONField(default=list)

    def get_daily_queue(self):
        return json.loads(self.daily_queue)

    def set_daily_queue(self, daily_queue):
        self.daily_queue = json.dumps(daily_queue)
        self.save()


class StudentSubtopicProgress(models.Model):
    student_id = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    subtopic_name = models.ForeignKey(Subtopic, on_delete=models.CASCADE)
    total_attempts = models.IntegerField(default=0)
    correct_attempts = models.IntegerField(default=0)
    last_reviewed = models.DateTimeField(default=None, null=True, blank=True)
    streak = models.IntegerField(default=0)

    def calculate_priority_score(self):
        subtopic = Subtopic.objects.get(subtopic_name=self.subtopic_name)
        student = self.student_id
        student = Student.objects.get(username=student.username)
        student_year_group = int(student.year_group)
        year_group = int(subtopic.year_group)
        rank = subtopic.rank
        max_rank = Subtopic.objects.filter(year_group=year_group).aggregate(models.Max('rank'))['rank__max']
        accuracy = (self.correct_attempts / self.total_attempts) if self.total_attempts > 0 else 0
        time_since_last_review = (timezone.now() - self.last_reviewed).days if self.last_reviewed else 0
        streak = self.streak
        priority_score = ((1 - accuracy) * 0.85) + ((35 - time_since_last_review) * 0.3) + (streak * 0.2) + \
                         ((max_rank - rank) * 0.1) + ((student_year_group - year_group) * 0.3)
        return priority_score

    def update_subtopic_progress(self, is_correct):
        self.total_attempts += 1
        if is_correct:
            self.correct_attempts += 1
            self.streak += 1
        else:
            self.streak = 0
        self.last_reviewed = timezone.now()
        self.save()





