from django.http import HttpResponse
from django.shortcuts import render

from books.models import Author, Genre, Book


# Create your views here.

def author_list(request):
    authors = Author.objects.all()
    authors_list = ""
    for author in authors:
        authors_list += f"<li>{author.name}</li>"
    return HttpResponse(f"<ul>{authors_list}</ul>")

def genre_list(request):
    genres = Genre.objects.all()
    genre_list = ""
    for genre in genres:
        genre_list += f"<li>{genre.name}</li>"
    return HttpResponse(f"<ul>{genre_list}</ul>")

def book_list(request):
    books = Book.objects.all()
    book_list = ""
    for book in books:
        book_list += f"<li>{book.name}</li>"
    return HttpResponse(f"<ul>{book_list}</ul>")


def all_list(request):
    books = Book.objects.all()
    authors = Author.objects.all()
    genres = Genre.objects.all()

    all_list = ""

    all_list += "<h3>📚 Kitoblar</h3><ul>"
    for book in books:
        all_list += f"<li>{book.name}</li>"
    all_list += "</ul>"

    all_list += "<h3>✍️ Mualliflar</h3><ul>"
    for author in authors:
        all_list += f"<li>{author.name}</li>"
    all_list += "</ul>"

    all_list += "<h3>🏷️ Janrlar</h3><ul>"
    for genre in genres:
        all_list += f"<li>{genre.name}</li>"
    all_list += "</ul>"

    return HttpResponse(all_list)