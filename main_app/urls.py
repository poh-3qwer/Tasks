from django.urls import path
from . import views

urlpatterns = [
    path('create-user/', views.create_user, name='create_user'),
    path('create-task/', views.create_task, name='create_task'),
    path('tasks/', views.task_list, name='task_list'),
    path('task/<int:task_id>/done/', views.change_task_status, name='change_task_status'),
    path('assign/<int:user_id>/', views.appoint_task_to_new_user, name='assign_task'),
]