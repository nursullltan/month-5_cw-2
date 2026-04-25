from django.contrib import admin
from .models import Category, Movie, Genre, Rating


admin.site.register(Movie)
admin.site.register(Category)
admin.site.register(Genre)
admin.site.register(Rating)

# Register your models here.
