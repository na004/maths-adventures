from .models import Student, Teacher, Parent, School, CustomUser, SchoolAdmin
from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm

class CreateSchoolAdminForm(UserCreationForm):
    class Meta:
        model = SchoolAdmin
        fields = ['first_name', 'last_name', 'email', 'password1', 'password2']

class CreateSchoolForm(ModelForm):
    class Meta:
        model = School
        fields = ['school_name', 'school_postcode']