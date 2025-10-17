from django.http import HttpResponse
from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Register(request):
    return render(request,'register.html')
def Login(request):
    return render(request,'login.html')


def Logout(request):
    return HttpResponse("Logged out")