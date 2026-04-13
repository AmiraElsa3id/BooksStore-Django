from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views_api import BookViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

from .views_model_api import book_list, book_detail

urlpatterns = [
    path('books-fb/', book_list, name='book-list'),
    path('books-fb/<int:pk>/', book_detail, name='book-detail'),
] + urlpatterns
