from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.

def home(request):
    return HttpResponse("Home")

def myfunction(request):

    #here you write logic 
    return HttpResponse('hello world')


def learn_django(request):
    
    return HttpResponse('<h1>Learn django</h1>')


def learn_math(request):
    a = 10 + 10
    return HttpResponse(a)

def learn_php(request):
    lang = '<h1> Hello PHP </h1>'
    return HttpResponse(lang)



# for chapter 6

