from django.contrib import admin
from django.urls import path,include
from books import views
from django.conf.urls.static import static
from django.conf import settings
app_name="books"
urlpatterns = [
    path('',views.Home.as_view(),name="home"),
    path('add',views.Addbooks.as_view(),name="add"),
    path('view',views.Viewbook.as_view(),name="view"),
    path('bookdetail/<int:i>',views.Bookdetail.as_view(),name="detail"),
    path('editbook/<int:i>',views.Editbook.as_view(),name="edit"),
    path('bookdelete/<int:i>',views.Bookdelete.as_view(),name="delete"),
    path('search',views.Search.as_view(),name="search")
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)