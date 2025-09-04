from django.shortcuts import render
from django.http import HttpResponse

def my_template_view(request):
    """
    A Django view that renders a template.
    """
    context = {
        'title': 'My Django App',
        'message': 'Hello from the template view!',
    }
    return render(request, 'my_template.html', context)

def home_view(request):
    """
    A simple home view.
    """
    return HttpResponse("Welcome to the Django app!")