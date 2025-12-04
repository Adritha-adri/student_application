from django import forms
from student_app.models import StudentModel

class Studentform(forms.ModelForm):
    class Meta:
        model=StudentModel
        fields=['name','roll_no','dept','email','marks']

