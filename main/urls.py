from django.urls import path
from . import views

urlpatterns = [
    path('authors/', views.author_list_create, name='author-list-create'),
    path('authors/<int:pk>/', views.author_detail, name='author-detail'),

    path('books/', views.book_list_create, name='book-list-create'),
    path('books/<int:pk>/', views.book_detail, name='book-detail'),

    path('articles/', views.article_list_create, name='article-list-create'),
    path('articles/<int:pk>/', views.article_detail, name='article-detail'),

    path('posts/', views.post_list_create, name='post-list-create'),
    path('posts/<int:pk>/', views.post_detail, name='post-detail'),
]
