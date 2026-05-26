from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.forms import UserCreationForm 
from django.contrib import messages
from .forms import CustomRegistrationForm
from django.contrib.auth.models import User

# Create your views here.

# def register(request):
#     if request.method == 'POST':
#         register_form = CustomRegistrationForm(request.POST)
#         if register_form.is_valid():
#             register_form.save()
#             username = register_form.cleaned_data.get('username')
#             messages.success(request, f'Account created for {username}!')
#             return redirect('users:login')
#     else:
#         register_form = CustomRegistrationForm()
#     return render(request, 'users/register.html', {'register_form': register_form})



# def register(request):
#     if request.method == 'POST':
#         register_form = CustomRegistrationForm(request.POST)

#         if register_form.is_valid():
#             email = register_form.cleaned_data.get('email')

#             if User.objects.filter(email=email).exists():
#                 messages.error(request, "Email already registered!")
#                 return render(
#                     request,
#                     'users/register.html',
#                     {'register_form': register_form}
#                 )

#             register_form.save()

#             username = register_form.cleaned_data.get('username')
#             messages.success(request, f'Account created for {username}!')

#             return redirect('users:login')

#     else:
#         register_form = CustomRegistrationForm()

#     return render(request, 'users/register.html', {'register_form': register_form})


def register(request):
    if request.method == 'POST':
        register_form = CustomRegistrationForm(request.POST)

        if register_form.is_valid():
            email = register_form.cleaned_data['email']

            if User.objects.filter(email=email).exists():
                messages.error(request, "Email already registered!")
                return render(
                    request,
                    'users/register.html',
                    {'register_form': register_form}
                )

            register_form.save()
            messages.success(request, "Account created successfully!")
            return redirect('users:login')

    else:
        register_form = CustomRegistrationForm()

    return render(request, 'users/register.html', {'register_form': register_form})

# def login(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             return redirect('login')  # Redirect to a success page.
#         else:
#             messages.error(request, 'Invalid username or password.')
#     return render(request, 'users/login.html')


# def login_user(request):
#     if request.method == "POST":
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)

#         if user is not None:
#             auth_login(request, user)
#             return redirect('todolist')
#         else:
#             messages.error(request, "Invalid username or password")

#     return render(request, 'users/login.html')


# def login_user(request):
#     if request.method == "POST":
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         remember_me = request.POST.get('remember_me')

#         user = authenticate(request, username=username, password=password)

#         if user is not None:
#             auth_login(request, user)

#             # Remember Me logic
#             if not remember_me:
#                 request.session.set_expiry(0)

#             return redirect('todolist')

#         else:
#             messages.error(request, "Invalid username or password")

#     return render(request, 'users/login.html')


def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        remember_me = request.POST.get('remember_me')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            auth_login(request, user)

            if not remember_me:
                request.session.set_expiry(0)

            return redirect('todolist')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'users/login.html')


def forgot_password(request):
    return render(request, 'users/forgot_password.html')


def logout(request):
    auth_logout(request)
    return redirect('users:login')