from django.shortcuts import render
from django.http import HttpResponse

def my_template_view(request):
    """
    A Django view that renders a template with context data.
    """
    # Sample context data
    context = {
        'title': 'My Django View',
        'message': 'Hello from the Django view!',
        'items': ['Item 1', 'Item 2', 'Item 3']
    }
    
    # Render the template with context
    return render(request, 'my_template.html', context)

def another_view(request):
    """
    Another example view that returns a simple HttpResponse.
    """
    return HttpResponse("This is a simple response from a Django view.")