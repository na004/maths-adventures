from django.forms import ModelForm, Form, FileField
from users.models import Teacher, Student, SchoolClass, School, SchoolAdmin, Parent
from django import forms


class UploadFileForm(forms.Form):
    file = forms.FileField(label="Select CSV file")

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['username', 'first_name', 'last_name', 'year_group', 'school_class']

class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = ['first_name', 'last_name']

class AddStudentForm(forms.ModelForm):
    parent_email_1 = forms.EmailField(required=False)
    parent_email_2 = forms.EmailField(required=False)

    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'year_group', 'school_class', 'parent_email_1', 'parent_email_2']

class AddTeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'email']

class AddClassForm(forms.ModelForm):
    class Meta:
        model = SchoolClass
        fields = ['class_name']

class SchoolSettingsForm(forms.ModelForm):
    class Meta:
        model = School
        fields = ['school_name', 'school_postcode']