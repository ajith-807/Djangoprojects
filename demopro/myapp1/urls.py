from django.urls import path,include
from myapp1 import views
urlpatterns = [
    path('third/',views.third,name="third"),
    path('fourth/',views.fourth,name="fourth"),
]