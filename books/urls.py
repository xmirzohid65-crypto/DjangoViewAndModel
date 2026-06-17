from django.urls import path

from config.urls import urlpatterns
from .views import author_list, genre_list

urlpatterns = [
    path('author-list', author_list),
    path('genre-list', genre_list),
]