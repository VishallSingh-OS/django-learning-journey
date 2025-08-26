from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def myapp2(request, **kwargs):
    status = kwargs.get('status')
    return HttpResponse(f'<h1> Hello my app 2 {status}<h1/>')