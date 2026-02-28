from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


class Category(models.Model):
    """Категория"""
    name = models.CharField("Категория", max_length=150)
    description = models.TextField("Описание", max_length=10000, null=True, blank=True)
    url = models.SlugField(max_length=180, unique=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Topic(models.Model):
    subject = models.CharField(max_length=255)
    last_updated = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, related_name='topics', on_delete=models.CASCADE)
    starter = models.ForeignKey('auth.User', related_name='topics', on_delete=models.CASCADE)

    def __str__(self):
        return self.subject


class Post(models.Model):
    message = models.TextField(max_length=4000)
    topic = models.ForeignKey(Topic, related_name='posts', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True)
    created_by = models.ForeignKey('auth.User', related_name='posts', on_delete=models.CASCADE)

    def __str__(self):
        return self.message


class Genre(models.Model):
    """Жанры"""
    name = models.CharField("Имя", max_length=150)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"


class Platform(models.Model):
    """Платформа"""
    name = models.CharField("Платформа", max_length=150)
    description = models.TextField("Описание", null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Платформа"
        verbose_name_plural = "Платформы"


class Players(models.Model):
    """Игроки"""
    name = models.CharField("Число Игроков", max_length=150)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Игрок"
        verbose_name_plural = "Игроки"


class Theme(models.Model):
    """Тема"""
    name = models.CharField("Тема", max_length=150)
    description = models.TextField("Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Тема"
        verbose_name_plural = "Темы"


class Games(models.Model):
    """Игры"""
    title = models.CharField("Название", max_length=150)
    tagline = models.CharField("Слоган", max_length=100, default='')
    description = models.TextField("Описание", null=False, blank=True)
    poster = models.ImageField("Фото", upload_to="games/")
    year = models.DateField("Дата выхода", default=timezone.now)
    platform_name = models.ManyToManyField(Platform, verbose_name="Платформа", related_name="game_platform")
    theme_name = models.ManyToManyField(Theme, verbose_name="Тема", related_name="game_theme")
    players_name = models.ManyToManyField(Players, verbose_name="Игрок", related_name="game_players")
    genres = models.ManyToManyField(Genre, verbose_name="Жанр")
    category = models.ForeignKey(
        Category, verbose_name="Категория", on_delete=models.SET_NULL, null=True
    )
    url = models.SlugField(max_length=150, unique=True)
    draft = models.BooleanField("Черновик", default=False)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Игра"
        verbose_name_plural = "Игры"


class Review(models.Model):
    RATING_CHOICES = (
        (1, 'Очень плохо'),
        (2, 'Плохо'),
        (3, 'Удовлетворительно'),
        (4, 'Хорошо'),
        (5, 'Отлично'),
    )

    game = models.ForeignKey(Games, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)
    comment = models.TextField("Комментарий", max_length=4000)
    rating = models.IntegerField("Оценка", choices=RATING_CHOICES, default=5)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f'{self.game} - {self.user.username}'

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
