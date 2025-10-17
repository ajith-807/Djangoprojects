from django.contrib import admin
from django.urls import path,include
from books import views
from django.conf.urls.static import static
from django.conf import settings
app_name="books"
urlpatterns = [
    path('',views.Home,name="home"),
    path('add',views.Add,name="add"),
    path('view',views.View,name="view"),
    path('bookdetail/<int:i>',views.bookdetail,name="detail"),
    path('editbook/<int:i>',views.editbook,name="edit"),
    path('bookdelete/<int:i>',views.bookdelete,name="delete"),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)