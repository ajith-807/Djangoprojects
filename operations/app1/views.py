from django.shortcuts import render

# Create your views here.
def addition(request):
    if(request.method=="POST"):
        print(request.POST)
        n1=int(request.POST['n1'])
        n2=int(request.POST['n2'])
        s=n1+n2
        context={'result':s}

        return render(request, 'addition.html',context)
    if(request.method=="GET"):
        return render(request,'addition.html')

def factorial(request):
    if(request.method=="POST"):
        print(request.POST)
        n1=int(request.POST['n1'])
        fact = 1
        for i in range(1, n1 + 1):
            fact *= i
        s = fact
        context={'result':s}
        return render(request,'factorial.html',context)
    if(request.method=="GET"):
        return render(request,'factorial.html')
def bmi(request):
    if request.method == "POST":
        h = float(request.POST['n1'])   # height in cm
        w = float(request.POST['n2'])   # weight in kg

        h = h / 100   # convert cm → m
        bmi = w / (h ** 2)

        context = {'result': round(bmi, 2)}
        return render(request, 'bmi.html', context)

    return render(request, 'bmi.html')
    if (request.method == "GET"):
        return render(request, 'bmi.html')