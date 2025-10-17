from django.contrib import admin
from django.urls import path,include
from myapp import views
urlpatterns = [
    path('',views.FirstPage,name="first"),
    path('second/',views.SecondPage,name="second"),
]