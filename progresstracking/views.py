import numpy as np
from django.shortcuts import render
from learning.models import Topic, QuestionAttempt, Subtopic
import plotly.express as px
def show_subtopic_progress(request, topic_name):
    student = request.user

    topic = Topic.objects.get(topic_name=topic_name)
    subtopics_per_topic = Subtopic.objects.filter(topic_name=topic.topic_name)

    subtopics = []
    for i in range(len(subtopics_per_topic)):
        subtopic = Subtopic.objects.get(subtopic_name=subtopics_per_topic[i].subtopic_name)
        subtopics.append(subtopic)

    topic_progress = QuestionAttempt.objects.filter(student_id=student, subtopic_name__in=subtopics)
    print(f"Topic progress {len(topic_progress)}")

    progress_matrix = np.zeros((1, len(subtopics)))

    subtopic_names = [[]]
    for subtopic in subtopics:
        subtopic_name = subtopic.subtopic_description
        subtopic_names[0].append(subtopic_name)
    print(f"Subtopic names {len(subtopic_names)}")

    for j in range(len(subtopics)):
        progress = topic_progress.filter(subtopic_name=subtopics[j])
        correct_attempts = 0
        total_attempts = len(progress)
        for i in range(len(progress)):
            if progress[i].correct:
                correct_attempts +=1
        print("Subtopic name: ", subtopics[j])
        print("Correct attempts: ", correct_attempts)
        print("Total attempts: ", total_attempts)

        if progress:
            if total_attempts == 0:
                percent_correct = 0
            else:
                percent_correct = round((correct_attempts / total_attempts * 100))
            progress_matrix[0][j] = percent_correct
        else:
            print("No progress found for subtopic: ", subtopics[j])

    fig = px.imshow(progress_matrix, color_continuous_scale='greens', x=subtopic_names[0], y=[' '])
    chart = fig.to_html()
    context = {'chart': chart}
    return render(request, 'student_progress_heatmap.html', context)



def show_topic_progress(request):
    student = request.user

    topics = list(Topic.objects.values_list("topic_name", flat=True))
    num_topics = len(topics)
    print("Number of topics:", num_topics)
    print("Topics:", topics)
    year_groups = ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5", "Year 6"]

    scores = [[] for y in range(num_topics)]

    for i in range(len(topics)):
        for j in range(6):
            num_questions_attempted = QuestionAttempt.objects.filter(
                student_id=student, subtopic_name__topic_name=topics[i], subtopic_name__year_group=j
            ).count()

            num_questions_correct = QuestionAttempt.objects.filter(
                student_id=student, subtopic_name__topic_name=topics[i], correct=True, subtopic_name__year_group=j
            ).count()

            if num_questions_attempted == 0:
                percent_correct = -1
            else:
                percent_correct = round((num_questions_correct / num_questions_attempted * 100))
            scores[i].append(percent_correct)

    print("Scores:", scores)

    fig = px.imshow(scores, color_continuous_scale='RdYlGn', x=year_groups, y=topics)
    fig.update_layout(
        title='Student Progress Heatmap',
        xaxis_title='Year Group',
        yaxis_title='Topic',
        xaxis=dict(side="top")
    )
    chart = fig.to_html()
    context = {'chart': chart}
    return render(request, 'student_progress_heatmap.html', context)

def show_topic_progress_not(request): #def show_subtopics_progress(request):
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

