from django import forms
from .models import CustomUser, Student, Teacher, Parent
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import Exam, Timetable, FeeStructure, NewsEvent, Infrastructure

# Custom User Form
class CustomUserForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'role', 'password1', 'password2']

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['user', 'contact', 'location', 'subjects_taught', 'class_headed', 'has_permissions']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'contact': forms.TextInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'subjects_taught': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'class_headed': forms.TextInput(attrs={'class': 'form-control'}),
            'has_permissions': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['user', 'class_name', 'parent_name', 'parent_contact', 'location', 'subjects']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'class_name': forms.TextInput(attrs={'class': 'form-control'}),
            'parent_name': forms.TextInput(attrs={'class': 'form-control'}),
            'parent_contact': forms.TextInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'subjects': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = ['user', 'contact', 'location', 'child']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'contact': forms.TextInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'child': forms.Select(attrs={'class': 'form-control'}),
        }

class ExamForm(forms.ModelForm):
    class Meta:
        model = Exam
        fields = '__all__'

class TimetableForm(forms.ModelForm):
    class Meta:
        model = Timetable
        fields = '__all__'

class FeeStructureForm(forms.ModelForm):
    class Meta:
        model = FeeStructure
        fields = '__all__'

class NewsEventForm(forms.ModelForm):
    class Meta:
        model = NewsEvent
        fields = '__all__'

class InfrastructureForm(forms.ModelForm):
    class Meta:
        model = Infrastructure
        fields = '__all__'
