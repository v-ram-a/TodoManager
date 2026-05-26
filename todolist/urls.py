from django.urls import path, include
from todolist import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('todolist/', views.todolist, name='todolist'),
    path('todolist/delete_task/<task_id>/', views.delete_task, name='delete_task'),
    path('todolist/edit_task/<task_id>/', views.edit_task, name='edit_task'),    
    path('todolist/edit_desc/<task_id>/', views.edit_desc, name='edit_desc'),
    path('todolist/complete/<task_id>/', views.complete, name='complete'),        
    path('todolist/pending/<task_id>/', views.pending, name='pending'),        
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
]
