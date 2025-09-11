from django.urls import path
from . import kumffalrsx

urlpatterns = [
    path('my-view/', kumffalrsx.my_template_view, name='my_template_view'),
    path('another-view/', kumffalrsx.another_view, name='another_view'),
]