from django.shortcuts import render, redirect
from .models import Author, Book, Article, Post
from .forms import AuthorForm, BookForm, ArticleForm, PostForm

def home(request):
    return render(request, 'main/home.html')

def create_author(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('authors_list')
    else:
        form = AuthorForm()
    return render(request, 'main/create_author.html', {'form': form})

def authors_list(request):
    authors = Author.objects.all()
    return render(request, 'main/authors_list.html', {'authors': authors})

def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books_list')
    else:
        form = BookForm()
    return render(request, 'main/create_book.html', {'form': form})

def books_list(request):
    books = Book.objects.select_related('author').all()
    return render(request, 'main/books_list.html', {'books': books})

def create_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('articles_list')
    else:
        form = ArticleForm()
    return render(request, 'main/create_article.html', {'form': form})

def articles_list(request):
    articles = Article.objects.select_related('author').all()
    return render(request, 'main/articles_list.html', {'articles': articles})

def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('posts_list')
    else:
        form = PostForm()
    return render(request, 'main/create_post.html', {'form': form})

def posts_list(request):
    posts = Post.objects.all()
    return render(request, 'main/posts_list.html', {'posts': posts})
