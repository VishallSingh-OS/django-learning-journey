from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def learn_dajngo(request, **kwargs):
    status = kwargs.get('status', 'Not allowed')
    print(status)
    return HttpResponse(f'<h1> Hello Django {status} <h1/>')