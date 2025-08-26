from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def myapp2(request):
    return HttpResponse("my app2 page")

def myapp2_me(request):

    return HttpResponse("my app2 me page ")