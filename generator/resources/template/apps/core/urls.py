"""URL configuration for the core application."""

from django.urls import path

from . import views


app_name = "core"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
]
