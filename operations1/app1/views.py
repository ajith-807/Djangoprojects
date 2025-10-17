from django.shortcuts import render
from app1.forms import AdditionForm

from app1.forms import BmiForm


def addition(request):
    if request.method=="POST":
        print(request.POST)#submitted data
        #creating form instance using submitted data
        form_instance=AdditionForm(request.POST)
        #check whether the data is valid
        if form_instance.is_valid():
            #process data
            data=form_instance.cleaned_data
            print(data)
            n1=data['num1']
            n2=data['num2']
            s=int(n1)+int(n2)
            context={'result':s,'form':form_instance}
            return render(request,'addition.html',context)
    if(request.method=="GET"):
        form_instance=AdditionForm()
        context={'form':form_instance}
        return render(request,'addition.html',context)

def bmi(request):
    if request.method=="POST":
        print(request.POST)
        form_instance=BmiForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)

            h = float(data['height'])  # height (cm)
            w = float(data['weight '])  # weight (kg)

            # convert height to meters
            h = h / 100

            bmi = round(w / (h ** 2), 2)

            context={'result':bmi,'form':form_instance}
            return render(request,'bmi.html',context)
    if(request.method=="GET"):
        form_instance=BmiForm()
        context={'form':form_instance}
        return render(request,'bmi.html',context)
from app1.forms import SignupForm
def SignupView(request):
    if(request.method=="POST"):
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            return render(request,'signup.html')
    if(request.method=="GET"):
        form_instance=SignupForm
        context={'form':form_instance}
        return render(request,'signup.html',context)
from app1.forms import CalorieForm
def Calorie(request):
    if(request.method=="POST"):
        form_instance=CalorieForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            h=data['height']
            w=data['weight']
            g=data['gender']
            a=data['age']
            al=float(data['activitylevel'])
            if(g=="male"):
                bmr=10*w+6.25*h-5*a+5
            else:
                bmr=10*w+6.25*h-5*a-161
            c=bmr*al
            context={'result':c,'form':form_instance}


            return render(request, 'calorie.html',context)
    if (request.method == "GET"):
        form_instance = CalorieForm
        context = {'form': form_instance}
        return render(request, 'calorie.html', context)
