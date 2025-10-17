from django.shortcuts import render
from app1.forms import EmployeeForm
from app1.models import Employee
# Create your views here.
def Home(request):
    return render(request,'home.html')
def Add(request):
    if (request.method == "POST"):
        form_instance = EmployeeForm(request.POST, request.FILES)
        if (form_instance.is_valid()):
            form_instance.save()
            return render(request, 'add.html')
    if (request.method == "GET"):
        form_instance = EmployeeForm()
        context = {'form': form_instance}
        return render(request, 'add.html', context)

def View(request):
    e=Employee.objects.all()
    context={'employee':e}
    return render(request, 'view.html', context)