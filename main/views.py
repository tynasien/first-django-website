from django.shortcuts import render, get_object_or_404
from .models import Category, Topic, Post, Games


def catalog(request):
    games = Games.objects.all()
    contextt = {
        'games': games
    }
    return render(request, 'main/catalog.html', contextt)


def index(request):
    games = Games.objects.all()
    context = {
        'games': games
    }
    return render(request, 'main/index.html', context)


def news(request):
    return render(request, "main/news.html")


def about(request):
    return render(request, 'main/about.html')


def register(request):
    return render(request, 'main/register.html')


def account(request):
    return render(request, 'main/profile.html')


def forum(request):
    return render(request, 'main/forum.html')
