from django.urls import path
from . import views
from django.urls import path


urlpatterns = [
    path('', views.index, name='home'),
    path('news/', views.news, name='news'),
    path('forum/', views.forum, name='forum'),
    path('forum/', views.forum, name='forum'),
    path('catalog/', views.catalog, name='catalog'),
    path('register', views.register, name='login'),
    path('profile', views.account, name='profile')
]
