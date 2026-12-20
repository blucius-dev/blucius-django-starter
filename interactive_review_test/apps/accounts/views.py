"""Views for the accounts application."""

from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import UserRegistrationForm


class RegisterView(CreateView):
    """Register a new user."""

    form_class = UserRegistrationForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("accounts:login")


class LoginView(auth_views.LoginView):
    """Authenticate existing users."""

    template_name = "accounts/login.html"


class LogoutView(auth_views.LogoutView):
    """Log out the current user."""

    next_page = reverse_lazy("accounts:login")
