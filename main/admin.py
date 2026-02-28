from django.contrib import admin
from .models import Category, Genre, Platform, Players, Theme, Games, Review


class GamesAdmin(admin.ModelAdmin):
    filter_horizontal = ('platform_name', 'theme_name', 'players_name', 'genres')


admin.site.register(Games, GamesAdmin)
admin.site.register(Category)
admin.site.register(Genre)
admin.site.register(Platform)
admin.site.register(Players)
admin.site.register(Theme)
admin.site.register(Review)
