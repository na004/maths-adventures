import numpy as np
from django.shortcuts import render
from learning.models import Topic, QuestionAttempt, Subtopic
import plotly.express as px
from django.contrib.auth.decorators import login_required

#student page
def progress_page(request):
    return render(request, 'student_progress_page.html')

def show_topic_progress(request):
    student = request.user

    topics = list(Topic.objects.exclude(topic_name='OtherTopic').values_list("topic_name", flat=True))
    year_group_labels = ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5", "Year 6"]
    year_group_values = [0, 1, 2, 3, 4, 5]

    scores = []

    for topic in topics:
        topic_scores = []
        for year_group in year_group_values:
            subtopics = Subtopic.objects.filter(topic_name=topic, year_group=year_group)

            if not subtopics.exists():
                topic_scores.append(-1)
                continue

            attempts = QuestionAttempt.objects.filter(
                student_id=student,
                subtopic_name__in=subtopics
            )

            total = attempts.count()
            correct = attempts.filter(correct=True).count()

            if total == 0:
                topic_scores.append(-1)
            else:
                percent_correct = round((correct / total) * 100)
                topic_scores.append(percent_correct)

        scores.append(topic_scores)

    fig = px.imshow(
        scores,
        x=year_group_labels,
        y=topics,
        zmin=-1,
        zmax=100,
        color_continuous_scale=[
            [0.0, "#d3d3d3"],   # -1 (missing) = light grey
            [0.00001, "red"],   # 0% correct
            [0.5, "yellow"],    # 50%
            [1.0, "green"]      # 100%
        ]
    )

    fig.update_traces(
        hovertemplate='Year Group: %{x}<br>Topic: %{y}<br>Score: %{z}%',
        xgap=1,
        ygap=1,
        showscale=False
    )

    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor='white',
        plot_bgcolor='white',
        coloraxis_showscale=False,
        xaxis=dict(
            side="top",
            showgrid=False,
            ticks="",
            tickfont=dict(size=18, family="Fredoka", color="black")
        ),
        yaxis=dict(
            showgrid=False,
            ticks="",
            tickfont=dict(size=18, family="Fredoka", color="black"),
        )
    )

    chart = fig.to_html()
    context = {'chart': chart}
    return render(request, 'student_progress_heatmap.html', context)

#def show_subtopic_progress(request):
    #return render(request, 'progress_bar.html')

def show_subtopic_progress(request):
    student = request.user
    topic_groups = {}

    topics = Topic.objects.exclude(topic_name='OtherTopic').all()
    for topic in topics:
        subtopics = []

        for subtopic in topic.subtopics.all():
            attempts = QuestionAttempt.objects.filter(student_id=student, subtopic_name=subtopic)

            correct_answers = attempts.filter(correct=True).count()
            total_answers = attempts.count()

            if total_answers > 0:
                score = round((correct_answers / total_answers) * 100)
            else:
                score = 0

            subtopics.append({
                'name': subtopic.subtopic_description,
                'score': score,
                'year': subtopic.year_group,
            })

        topic_groups[topic.topic_name] = subtopics

    return render(request, 'student_subtopic_progress.html', {'topic_groups': topic_groups})


def get_status(score):
    """Helper function to return the mastery status based on score."""
    if score >= 70:
        return 'Mastered'
    elif score >= 40:
        return 'Learning'
    return 'Not Started'


def show_topic_progress_not(request): #def show_subtopics_progress(request):
    # this is subtopics
    student = request.user
    #topics = list(Topic.objects.values_list("topic_name", flat=True))
    topic = Topic.objects.get(topic_name='Fractions, Decimals and Percentages')  # change to for loop to get all topics later
    subtopics = list(Subtopic.objects.filter(topic_name=topic).values_list("subtopic_name", flat=True))
    subtopic_year_groups = list(Subtopic.objects.filter(topic_name=topic).values_list("year_group", flat=True))
    num_subtopics = len(subtopics)
    year_groups = ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5", "Year 6"]

    subtopics_count = [0 for y in range(6)]
    for i in range(6):
        for j in range(num_subtopics):
            if subtopic_year_groups[j] == i+1:
                subtopics_count[i] = 1 + subtopics_count[i]
    max_subtopics = max(subtopics_count)

    subtopics_per_year = [[" "] * max_subtopics for i in range(6)]
    scores = [[0] * max_subtopics for i in range(6)]
    text_annotations = [[""] * max_subtopics for _ in range(6)]

    count = 0
    for i in range(6):
        for j in range(max_subtopics):
            if j < subtopics_count[i]:
                subtopic = Subtopic.objects.get(subtopic_name=subtopics[count])
                num_questions_attempted = QuestionAttempt.objects.filter(
                    student_id=student, subtopic_name=subtopic
                ).count()

                num_questions_correct = QuestionAttempt.objects.filter(
                    student_id=student, subtopic_name=subtopic, correct=True
                ).count()

                if num_questions_attempted == 0:
                    percent_correct = 0.25
                else:
                    percent_correct = round((num_questions_correct / num_questions_attempted * 100))
                scores[i][j] = (50+(percent_correct/2))/100
                subtopics_per_year[i][j] = subtopic.subtopic_description
                count += 1
                text_annotations[i][j] = f"{subtopic.subtopic_name}"
            else:
                scores[i][j] = 0
                subtopics_per_year[i][j] = " "
                text_annotations[i][j] = " "

    print("Subtopics per year:", subtopics_per_year)
    print("Scores:", scores)

    colour_scale = [
        [0, "#D3D3D3"],  # dark grey (-2)
        [0.25, "#808080"],  # light grey (-1)
        [0.50, "red"],
        [0.75, "yellow"],
        [1.00, "green"]
    ]

    fig = px.imshow(scores,
                    color_continuous_scale=colour_scale,
                    labels=dict(x="Subtopics", y="Year Group", color="Score (%)"),
                    y=year_groups,
                    text_auto=True
                    )

    fig.update_traces(text=text_annotations, texttemplate="%{text}", hoverinfo="text")

    fig.update_layout(
        title='Student Subtopic Progress Heatmap',
        xaxis_title='Year Group',
        yaxis_title='Subtopic',
        xaxis=dict(side="top")
    )
    chart = fig.to_html()
    context = {'chart': chart}
    return render(request, 'student_progress_heatmap.html', context)

#teacher page


