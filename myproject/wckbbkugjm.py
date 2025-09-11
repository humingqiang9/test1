from django.shortcuts import render
from django.http import HttpResponse

def my_template_view(request):
    """
    A Django view that renders a template.
    """
    context = {
        'title': 'My Django App',
        'message': 'Hello from the template view!'
    }
    return render(request, 'myapp/index.html', context)

def alternative_view(request):
    """
    An alternative view that returns a simple HTTP response.
    """
    return HttpResponse("This is a simple response from the alternative view.")