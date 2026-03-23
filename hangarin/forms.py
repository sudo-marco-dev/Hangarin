from django import forms
from .models import Task, SubTask, Note


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'deadline', 'status', 'category', 'priority']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full bg-white border border-gray-300 rounded-md px-4 py-2.5 text-psu-navy focus:outline-none focus:border-psu-peach focus:ring-1 focus:ring-psu-peach transition shadow-sm',
                'placeholder': 'Enter assignment title...'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full bg-white border border-gray-300 rounded-md px-4 py-2.5 text-psu-navy focus:outline-none focus:border-psu-peach focus:ring-1 focus:ring-psu-peach transition shadow-sm',
                'rows': 4,
                'placeholder': 'Add academic details...'
            }),
            'deadline': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'w-full bg-white border border-gray-300 rounded-md px-4 py-2.5 text-psu-navy focus:outline-none focus:border-psu-peach focus:ring-1 focus:ring-psu-peach transition shadow-sm [color-scheme:light]'
            }),
            'status': forms.Select(attrs={
                'class': 'w-full bg-white border border-gray-300 rounded-md px-4 py-2.5 text-psu-navy focus:outline-none focus:border-psu-peach focus:ring-1 focus:ring-psu-peach transition shadow-sm'
            }),
            'category': forms.Select(attrs={
                'class': 'w-full bg-white border border-gray-300 rounded-md px-4 py-2.5 text-psu-navy focus:outline-none focus:border-psu-peach focus:ring-1 focus:ring-psu-peach transition shadow-sm'
            }),
            'priority': forms.Select(attrs={
                'class': 'w-full bg-white border border-gray-300 rounded-md px-4 py-2.5 text-psu-navy focus:outline-none focus:border-psu-peach focus:ring-1 focus:ring-psu-peach transition shadow-sm'
            }),
        }


class SubTaskForm(forms.ModelForm):
    class Meta:
        model = SubTask
        fields = ['title']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full bg-white border border-gray-300 rounded-md px-3 py-2 text-sm text-psu-navy focus:outline-none focus:border-psu-peach focus:ring-1 focus:ring-psu-peach transition shadow-sm',
                'placeholder': 'Add checklist item...'
            })
        }


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'w-full bg-[#FFF8F5] border border-orange-200 rounded-md px-3 py-2 text-sm text-psu-navy focus:outline-none focus:border-psu-peach focus:ring-1 focus:ring-psu-peach transition shadow-sm',
                'rows': 3,
                'placeholder': 'Jot down an academic note...'
            })
        }
