from django.db import models


# Create your models here.
from users.models import Student
from django.db import models
from django.contrib.auth import get_user_model
from django.utils.timezone import now
from django.utils import timezone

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


SHORT_TIME_LIMIT = 15
DAILY_LIMIT = 10

class StudentSubtopicProgress(models.Model):
  student_id = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
  subtopic_name = models.ForeignKey(Subtopic, on_delete=models.CASCADE)
  STATUS_CHOICES = [
      ('new', 'New'),
      ('learning', 'Learning'),
      ('review', 'Review'),
      ('later', 'Later'),
  ]
  status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='new')
  last_reviewed = models.DateTimeField(default=None, null=True, blank=True)
  next_review = models.DateTimeField(default=None, null=True, blank=True)
  review_interval = models.IntegerField(default=1)
  ease_factor = models.FloatField(default=2.5)
  total_attempts = models.IntegerField(default=0)
  correct_attempts = models.IntegerField(default=0)

  def categorise_subtopic(self):
      if self.subtopic_name.year_group <= self.student_id.year_group:
          if self.total_attempts == 0:
              return 'new'
          elif  self.next_review <= timezone.now().date():
              return 'review'
          else:
              return 'learning'
      else:
          return 'later'

  def set_ease_factor(self, correct, time):
      if correct:
          if time<SHORT_TIME_LIMIT:
              difficulty = 5
          else:
              difficulty = 4
      else:
          if time<SHORT_TIME_LIMIT:
              difficulty = 2
          else:
              difficulty = 3
      self.ease_factor += (0.1 - (5 - difficulty) * (0.08 + (5 - difficulty) * 0.02))
      max(self.ease_factor, 1.3)
      self.save()

  def set_review_interval(self):
      self.review_interval = max((self.review_interval*self.ease_factor), 1)
      self.save()

def get_subtopics_to_review(student):
      student_progress = StudentSubtopicProgress.objects.filter(student_id=student)

      if not student_progress:
          subtopics = Subtopic.objects.all()
          new_progress = []
          for subtopic in subtopics:
              student_progress = StudentSubtopicProgress.objects.create(
                  student_id=student,
                  subtopic_name=subtopic,
                  review_interval=1,
                  ease_factor=2.5,
                  total_attempts=0,
                  correct_attempts=0
              )
              student_progress.save()
              new_progress.append(student_progress)
          for progress in new_progress:
              progress.status = progress.categorise_subtopic()
              progress.save()
          student_progress = StudentSubtopicProgress.objects.filter(student_id=student)

      due_to_review = list(student_progress.filter(next_review__lte=timezone.now()).order_by(
          'subtopic_name__year_group', 'subtopic_name__rank'))[:DAILY_LIMIT]
      if len(due_to_review) <= DAILY_LIMIT:
          new_subtopics = student_progress.filter(status='new').order_by('subtopic_name__year_group',
                                                                                        'subtopic_name__rank')
          if new_subtopics:
              for subtopic in new_subtopics:
                  if len(due_to_review) <= DAILY_LIMIT:
                      due_to_review.append(subtopic)
                  else:
                      break
              if len(due_to_review) <= DAILY_LIMIT:
                  subtopics_to_review = StudentSubtopicProgress.objects.all().order_by('next_review')
                  for subtopic in subtopics_to_review:
                      if len(due_to_review) <= DAILY_LIMIT:
                          due_to_review.append(subtopic)
                      else:
                          break
      else:
          due_to_review = due_to_review[:DAILY_LIMIT]

      data = [
          {
              "subtopic_name": progress.subtopic_name,
              "year_group": progress.subtopic_name.year_group,
              "status": progress.status,
              "last_reviewed": progress.last_reviewed,
              "next_review": progress.next_review,
              "review_interval": progress.review_interval,
              "ease_factor": progress.ease_factor,
          }
          for progress in due_to_review
      ]
      return data



