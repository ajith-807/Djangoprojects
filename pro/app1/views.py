from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def Home(request):
    return HttpResponse("Welcome to new Django App")
def Index(request):
    return HttpResponse("Index")