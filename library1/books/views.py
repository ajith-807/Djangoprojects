from django.shortcuts import render,redirect
from books.forms import BookForm
from books.models import Book
from django.views import View
# Create your views here.
# def Home(request):
#     return render(request,'home.html')
#     return redirect('books:viewbooks')
class Home(View):
    def get(self,request):
        return render(request,'home.html')
class Addbooks(View):
    def post(self,request):
        print(request.POST)
        print(request.FILES)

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
    def get(self,request):
        form_instance = BookForm()
        context = {'form': form_instance}
        return render(request, 'addbooks.html', context)


# def View(request):
#     b=Book.objects.all()
#     context={'books':b}
#     return render(request,'viewbooks.html',context)
class Viewbook(View):
    def get(self,request):
        b=Book.objects.all()
        context={'books':b}
        return render(request,'viewbooks.html',context)


# def bookdetail(request,i):
#     if(request.method=="GET"):
#         b=Book.objects.get(id=i)
#         context={'book':b}
#         return render(request,'bookdetail.html',context)
class Bookdetail(View):
    def get(self,request,i):
        b=Book.objects.get(id=i)
        context={'book':b}
        return render(request, 'bookdetail.html', context)
# def editbook(request,i):
#     if (request.method == "POST"):
#         b=Book.objects.get(id=i)
#         form_instance = BookForm(request.POST,request.FILES,instance=b)
#         if (form_instance.is_valid()):
#             form_instance.save()
#             return redirect('books:view')
class Editbook(View):
    def post(self,request,i):
        b = Book.objects.get(id=i)
        form_instance = BookForm(request.POST,request.FILES,instance=b)
        if (form_instance.is_valid()):
            form_instance.save()
            return redirect('books:view')

    # if(request.method=="GET"):
    #     b=Book.objects.get(id=i)
    #     form_instance=BookForm(instance=b)
    #     context={'form':form_instance}
    #     return render(request, 'editbook.html',context)
    def get(self,request,i):
        b = Book.objects.get(id=i)
        form_instance = BookForm(instance=b)
        context = {'form': form_instance}
        return render(request, 'editbook.html', context)

# def bookdelete(request,i):
#     b=Book.objects.get(id=i)
#     b.delete()
#     return redirect('books:view')
class Bookdelete(View):
    def get(self,request,i):
        b=Book.objects.get(id=i)
        b.delete()
        return redirect('books:view')

from django.db.models import Q
class Search(View):
    def get(self,request):
        query=request.GET['q']
        #print(query)
        if query:
            b=Book.objects.filter(Q(author__icontains=query)|Q(title__icontains=query)|Q(language__icontains=query))
            context={'book':b}
            return render(request,'search.html',context)