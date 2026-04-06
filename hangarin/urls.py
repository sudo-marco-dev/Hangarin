from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('tasks/create/', views.TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/', views.task_detail, name='task_detail'),
    path('tasks/<int:pk>/edit/', views.TaskUpdateView.as_view(), name='task_update'),
    path('tasks/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),
    path('subtasks/<int:pk>/toggle/', views.toggle_subtask, name='toggle_subtask'),

    # Management Dashboard
    path('management/', views.ManagementDashboardView.as_view(), name='management_dashboard'),

    # Category Management
    path('management/categories/', views.CategoryListView.as_view(), name='category_list'),
    path('management/categories/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('management/categories/<int:pk>/edit/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('management/categories/<int:pk>/delete/', views.CategoryDeleteView.as_view(), name='category_delete'),

    # Priority Management
    path('management/priorities/', views.PriorityListView.as_view(), name='priority_list'),
    path('management/priorities/create/', views.PriorityCreateView.as_view(), name='priority_create'),
    path('management/priorities/<int:pk>/edit/', views.PriorityUpdateView.as_view(), name='priority_update'),
    path('management/priorities/<int:pk>/delete/', views.PriorityDeleteView.as_view(), name='priority_delete'),
]
