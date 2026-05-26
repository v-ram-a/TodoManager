
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# Create your views here.
# def todolist(request):
#     return HttpResponse("<h1>This is the todo list page.</h1>")

def welcomePage(request):
    return HttpResponse("<h1>Welcome to the Todo Manager!</h1>")