from django import forms
from .models import Author, Book, Article, Post

class AuthorForm(forms.ModelForm):   
    class Meta:
        model = Author
        fields = ['first_name', 'last_name']
        
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'published_date', 'summary']

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content', 'author']   

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'body']
