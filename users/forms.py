from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.forms import FileField, Form, ModelForm
from .models import Student, Teacher, Parent, School, CustomUser, SchoolAdmin
from django.forms import ModelForm
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

#password = User.objects.make_random_password()

class TeacherForm(ModelForm):
    class Meta:
        model = Teacher
        fields = ["first_name", "last_name", "email"]
        #create random password and generate usernames from name
        #then create reset password page to change password
        # school id from admin


class UploadForm(Form):
    teachers_file = FileField()

'''
class CreateSchoolAdminForm(UserCreationForm):
    school_name = forms.CharField(max_length=100)
    school_postcode = forms.CharField(max_length=100)

    class Meta:
        model = SchoolAdmin
        fields = [
                  'password1',
                  'password2',
                  'first_name',
                  'last_name',
                  'email',
                  'school_name',
                  'school_postcode']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = "school_admin"
        user.save()

        school = School.objects.create(
            school_name=self.cleaned_data['school_name'],
            school_postcode=self.cleaned_data['school_postcode']
        )

        school_admin = SchoolAdmin.objects.create(
            school_admin_id=user.id,
            username=user.username,
            email=user.email,
            password=user.password,
            role="school_admin",
            school_id=school
        )

        return school_admin
'''

class CreateSchoolAdminForm(UserCreationForm):
    class Meta:
        model = SchoolAdmin
        fields = ['first_name', 'last_name', 'email', 'username', 'password1', 'password2']

class CreateSchoolForm(ModelForm):
    class Meta:
        model = School
        fields = ['school_name', 'school_postcode']