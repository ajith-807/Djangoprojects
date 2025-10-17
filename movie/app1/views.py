from django.shortcuts import render

from app1.forms import MovieForm
from app1.models import MovieDetail

# Create your views here.

def movielist(request):
    return render(request, 'home.html')
def addmovie(request):
    if(request.method=="POST"):
        form_instance=MovieForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return render(request,'addmovie.html')
    if(request.method=="GET"):
        form_instance=MovieForm()
        context={'form':form_instance}
        return render(request,'addmovie.html',context)
def viewmovie(request):
    m=MovieDetail.objects.all()
    context={'movie':m}
    return render(request,'viewmovie.html',context)
def Moviedetail(request,i):
    if (request.method == "GET"):
        m = MovieDetail.objects.get(id=i)
        context = {'movie': m}
        return render(request, 'moviedetails.html', context)
