
import numpy as np
import seaborn as sn
import matplotlib.pyplot as plt
from learning.models import StudentSubtopicProgress, Subtopic, Topic
from users.models import Student

def get_student_progress_heatmap(student):
    subtopics = Subtopic.objects.all()
    #topics = Topic.objects.all()
    topic = Topic.objects.filter(topic_name='Addition and Subtraction')
    topics_progress = []

    #for topic in topics:
    student_progress = StudentSubtopicProgress.objects.filter(student_id=student, topic_name=topic).order_by('subtopic_name__year_group',
                                                                                          'subtopic_name__rank')#'subtopic_name__topic_name',
    progress_matrix = np.zeros((1, len(subtopics)))

    for j in range (len(subtopics)):
        progress = student_progress.filter(subtopic_name=subtopics[j])
        attempts_correct = round((progress[0].correct_attempts/progress[0].total_attempts*100),2)
        progress_matrix[1][j] = attempts_correct

    return topics_progress







