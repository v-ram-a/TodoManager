from django import forms
from todolist.models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model=Task
        fields = ['task', 'description', 'is_completed']
        
class DescriptionForm(forms.ModelForm):
    class Meta:
        model=Task
        fields = ['description']

class EditTaskForm(forms.ModelForm):
    class Meta:
        model=Task
        fields = ['task']