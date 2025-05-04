from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.shortcuts import redirect

def unauthenticated_user(view_func):
    def wrapper_func(request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('choose_role')
        else:
            return view_func(request, *args, **kwargs)
    return wrapper_func

def student_user(view_func):
    def wrapper_func(request, *args, **kwargs):
        if request.user.is_authenticated and hasattr(request.user, 'student'):
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponse("You are not authorised to view this page.")
    return wrapper_func

def teacher_user(view_func):
    def wrapper_func(request, *args, **kwargs):
        if request.user.is_authenticated and hasattr(request.user, 'teacher'):
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponse("You are not authorised to view this page.")
    return wrapper_func

def school_admin_user(view_func):
    def wrapper_func(request, *args, **kwargs):
        if request.user.is_authenticated and hasattr(request.user, 'schooladmin'):
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponse("You are not authorised to view this page.")
    return wrapper_func

def parent_user(view_func):
    def wrapper_func(request, *args, **kwargs):
        if request.user.is_authenticated and hasattr(request.user, 'parent'):
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponse("You are not authorised to view this page.")
    return wrapper_func