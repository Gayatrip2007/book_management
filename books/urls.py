
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    BookViewSet,
    dashboard,
    book_list,
    book_create,
    book_edit,
    book_delete
)

router = DefaultRouter()
router.register('books', BookViewSet)

urlpatterns = [
    path('', book_list, name='book_list'),
    path('dashboard/', dashboard, name='dashboard'),
    path('add/', book_create, name='book_create'),
    path('edit/<int:pk>/', book_edit, name='book_edit'),
    path('delete/<int:pk>/', book_delete, name='book_delete'),
    path('', include(router.urls)),
]
