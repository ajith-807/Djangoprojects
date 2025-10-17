from django.shortcuts import render,redirect
from books.forms import BookForm
from books.models import Book
# Create your views here.
def Home(request):
    return render(request,'home.html')
    return redirect('books:viewbooks')
def Add(request):
    if(request.method=="POST"):
        form_instance=BookForm(request.POST,request.FILES)
        if(form_instance.is_valid()):
            form_instance.save()
            # data=form_instance.cleaned_data
            # print(data)
            # t=data['title']
            # a=data['author']
            # p=data['price']
            # pg=data['pages']
            # l=data['language']
            # b=Book.objects.create(title=t,author=a,price=p,pages=pg,language=l)
            # b.save()

            return render(request,'addbooks.html')
    if (request.method == "GET"):
        form_instance = BookForm()
        context = {'form': form_instance}
        return render(request, 'addbooks.html', context)

    return render(request,'addbooks.html')
def View(request):
    b=Book.objects.all()
    context={'books':b}
    return render(request,'viewbooks.html',context)

def bookdetail(request,i):
    if(request.method=="GET"):
        b=Book.objects.get(id=i)
        context={'book':b}
        return render(request,'bookdetail.html',context)

def editbook(request,i):
    if (request.method == "POST"):
        b=Book.objects.get(id=i)
        form_instance = BookForm(request.POST,request.FILES,instance=b)
        if (form_instance.is_valid()):
            form_instance.save()
            return redirect('books:view')
    if(request.method=="GET"):
        b=Book.objects.get(id=i)
        form_instance=BookForm(instance=b)
        context={'form':form_instance}
        return render(request, 'editbook.html',context)

def bookdelete(request,i):
    b=Book.objects.get(id=i)
    b.delete()
    return redirect('books:view')
