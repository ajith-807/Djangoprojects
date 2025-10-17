from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
# def FirstPage(request):
#     return HttpResponse("FirstPage")
# def SecondPage(request):
#     return HttpResponse("SecondPage")

def FirstPage(request):
    context={'name':'arun','age':23}
    return render(request,'first.html',context)
def SecondPage(request):
    context={'place':'ekm'}
    return render(request,'second.html',context)