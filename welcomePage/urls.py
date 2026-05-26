from django.urls import path, include
from welcomePage import views

urlpatterns = [
    path('', views.welcomePage, name='welcomePage'),
]
