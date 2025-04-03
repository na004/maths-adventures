from django.forms import ModelForm, Form, FileField
from users.models import Teacher
from django import forms


'''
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

class UploadFileForm(forms.Form):
    file = forms.FileField(label="Select CSV file")
