"""Views for the core application."""

from django.views.generic import TemplateView


class HomeView(TemplateView):
    """Display the application homepage."""

    template_name = "core/home.html"
