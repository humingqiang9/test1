from django.shortcuts import render
from django.http import HttpResponse

def sample_view(request):
    """
    A sample Django view that renders a template
    """
    context = {
        'title': 'Sample Page',
        'message': 'Hello from the Django view!',
        'items': ['Item 1', 'Item 2', 'Item 3']
    }
    return render(request, 'sample_template.html', context)

def another_view(request):
    """
    Another Django view example that returns a simple HttpResponse
    """
    return HttpResponse("This is another view!")

# This is a randomly named file containing Django views