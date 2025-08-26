from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home(request):
    return HttpResponse('home page')

def myapp1(request):
    return HttpResponse('my app1 page')