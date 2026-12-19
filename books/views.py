
from django.shortcuts import render, redirect, get_object_or_404
from django.db import models

from rest_framework import viewsets

from .models import Book
from .serializers import BookSerializer
from .forms import BookForm


# REST API
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


# Dashboard
def dashboard(request):
    total_books = Book.objects.count()
    total_authors = Book.objects.values('author').distinct().count()
    total_publishers = Book.objects.values('publisher').distinct().count()

    return render(request, 'books/dashboard.html', {
        'total_books': total_books,
        'total_authors': total_authors,
        'total_publishers': total_publishers
    })


# Display and search books
def book_list(request):
    query = request.GET.get('q', '')

    books = Book.objects.all()

    if query:
        books = books.filter(
            models.Q(book_name__icontains=query) |
            models.Q(author__icontains=query) |
            models.Q(publisher__icontains=query)
        )

    return render(request, 'books/book_list.html', {
        'books': books,
        'query': query
    })


# Add a book
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()

    return render(request, 'books/book_form.html', {
        'form': form,
        'title': 'Add New Book'
    })


# Edit a book
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm(instance=book)

    return render(request, 'books/book_form.html', {
        'form': form,
        'title': 'Edit Book'
    })


# Delete a book
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return render(request, 'books/book_confirm.html', {
        'book': book
    })
