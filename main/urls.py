from django.urls import path
from . import views

urlpatterns = [
    path('authors/create/', views.create_author, name='create_author'),
    path('authors/', views.authors_list, name='authors_list'),

    path('books/create/', views.create_book, name='create_book'),
    path('books/', views.books_list, name='books_list'),

    path('articles/create/', views.create_article, name='create_article'),
    path('articles/', views.articles_list, name='articles_list'),

    path('posts/create/', views.create_post, name='create_post'),
    path('posts/', views.posts_list, name='posts_list'),
]
