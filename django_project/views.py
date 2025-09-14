import random
import string
from django.shortcuts import render
from django.http import HttpResponse


def random_string_view(request):
    """
    A Django view that renders a template with some context data.
    """
    # Generate some random data to pass to the template
    random_data = {
        'random_string': ''.join(random.choices(string.ascii_letters + string.digits, k=10)),
        'random_number': random.randint(1, 100),
    }
    
    # Render the template with the context data
    return render(request, 'random_template.html', random_data)


def simple_hello_view(request):
    """
    A simple Django view that renders a template without context data.
    """
    return render(request, 'hello_template.html')