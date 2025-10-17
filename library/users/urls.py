from django.contrib import admin
from django.urls import path,include
from users import views
app_name="users"
urlpatterns = [
    path('register',views.Register,name="register"),
    path('login',views.Login,name="login"),
    path('logout',views.Logout,name="logout")
]