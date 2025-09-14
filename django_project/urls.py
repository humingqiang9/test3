from django.urls import path
from . import fjntwcyr

urlpatterns = [
    path('random/', fjntwcyr.random_string_view, name='random_string'),
    path('hello/', fjntwcyr.simple_hello_view, name='hello'),
]