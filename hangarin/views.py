from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin

from .models import Task, SubTask, Note
from .forms import TaskForm, SubTaskForm, NoteForm


def task_list(request):
    tasks = Task.objects.select_related('category', 'priority').all()

    # Filtering
    status = request.GET.get('status')
    category_id = request.GET.get('category')
    priority_id = request.GET.get('priority')

    if status:
        tasks = tasks.filter(status=status)
    if category_id:
        tasks = tasks.filter(category_id=category_id)
    if priority_id:
        tasks = tasks.filter(priority_id=priority_id)

    context = {
        'tasks': tasks.order_by('deadline'),
        'active_status': status,
        'active_category': int(category_id) if category_id else None,
        'active_priority': int(priority_id) if priority_id else None,
    }
    return render(request, 'hangarin/task_list.html', context)


def task_detail(request, pk):
    task = get_object_or_404(
        Task.objects.select_related('category', 'priority')
                    .prefetch_related('notes', 'subtasks'),
        pk=pk
    )

    if request.method == 'POST':
        if 'add_subtask' in request.POST:
            subtask_form = SubTaskForm(request.POST)
            if subtask_form.is_valid():
                subtask = subtask_form.save(commit=False)
                subtask.parent_task = task
                subtask.save()
                messages.success(request, 'Subtask added.')
                return redirect('task_detail', pk=task.pk)
        
        elif 'add_note' in request.POST:
            note_form = NoteForm(request.POST)
            if note_form.is_valid():
                note = note_form.save(commit=False)
                note.task = task
                note.save()
                messages.success(request, 'Note added.')
                return redirect('task_detail', pk=task.pk)

    context = {
        'task': task,
        'notes': task.notes.order_by('-created_at'),
        'subtasks': task.subtasks.order_by('created_at'),
        'subtask_form': SubTaskForm(),
        'note_form': NoteForm(),
    }
    return render(request, 'hangarin/task_detail.html', context)


def toggle_subtask(request, pk):
    if request.method == 'POST':
        subtask = get_object_or_404(SubTask, pk=pk)
        subtask.status = 'Completed' if subtask.status == 'Pending' else 'Pending'
        subtask.save()
    return redirect('task_detail', pk=subtask.parent_task.pk)


class TaskCreateView(SuccessMessageMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'hangarin/task_form.html'
    success_message = 'Task "%(title)s" created successfully!'

    def get_success_url(self):
        return reverse_lazy('task_detail', kwargs={'pk': self.object.pk})


class TaskUpdateView(SuccessMessageMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'hangarin/task_form.html'
    success_message = 'Task "%(title)s" updated successfully!'

    def get_success_url(self):
        return reverse_lazy('task_detail', kwargs={'pk': self.object.pk})


class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'hangarin/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, f'Task "{self.object.title}" deleted.')
        return super().form_valid(form)
