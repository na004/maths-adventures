

from lib2to3.fixes.fix_input import context

from django.shortcuts import render

# views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from django.http import HttpResponse
from learning.models import Topic
from django.contrib.auth import logout


'''
student_dashboard(request):
    if request.user.is_authenticated and request.user.role == 'student':
        topics = Topic.objects.all()
        #print(f"DEBUG: Topics retrieved - {topics}")# You can filter based on other parameters like year group or difficulty
        return render(request, 'student_dashboard.html', {'topics': topics})
    else:
        return redirect('login')
'''
@login_required
def student_dashboard(request):
    return render(request, 'student_dashboard.html', {'message': 'Welcome to the Student Dashboard'})

def school_admin_dashboard(request):
    return render(request, 'school_admin_dashboard2.html', {'message': 'Welcome to the School Admin Dashboard'})
def teacher_dashboard(request):
    return render(request, 'teacher_dashboard.html', {'message': 'Welcome to the Teacher Dashboard'})

def parent_dashboard(request):
    return render(request, 'parent_dashboard.html', {'message': 'Welcome to the Parent Dashboard'})



@login_required
def redirect_after_login(request):
    # Check the user role (e.g., if you have a 'Student' role field in the user model or groups)
    if request.user.groups.filter(name='Students').exists():
        return redirect('student_dashboard')  # URL name for student dashboard
    elif request.user.groups.filter(name='Teachers').exists():
        return redirect('teacher_dashboard')  # URL name for teacher dashboard
    elif request.user.groups.filter(name='Parents').exists():
        return redirect('parent_dashboard')
    elif request.user.groups.filter(name='SchoolAdmins').exists():
        return redirect('school_admin_dashboard')
    else:
        return redirect('home')  # Fallback redirect if no group matches

def custom_logout(request):
    logout(request)
    return redirect('login')