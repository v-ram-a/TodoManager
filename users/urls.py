from django.urls import path, include
from users import views as user_views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('register/', user_views.register, name='register'),
    path('login/', user_views.login_user, name='login'),
    # path('forgot-password/', user_views.forgot_password, name='forgot_password'),
    path('logout/', user_views.logout, name='logout'),
    path(
        'forgot-password/',
        auth_views.PasswordResetView.as_view(
            template_name='users/forgot_password.html'
        ),
        name='forgot_password'
    ),

    path(
        'password-reset-done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='users/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='users/password_reset_confirm.html'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset-complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='users/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
    # path('profile/', user_views.profile, name='profile'),
    # path('profile/update/', user_views.update_profile, name='update_profile'),
    # path('profile/delete/', user_views.delete_account, name='delete_account'),
    # path('password_change/', user_views.change_password, name='change_password'),
    # path('password_reset/', user_views.password_reset_request, name='password_reset'),
    # path('password_reset/done/', user_views.password_reset_done, name='password_reset_done'),
    # path('reset/<uidb64>/<token>/', user_views.password_reset_confirm, name='password_reset_confirm'),
    # path('reset/done/', user_views.password_reset_complete, name='password_reset_complete'),
]