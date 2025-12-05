from django.http import JsonResponse, HttpResponseNotAllowed
from django.shortcuts import get_object_or_404
from .models import Author, Book, Article, Post
import json


def author_list_create(request):
    if request.method == "GET":
        authors = Author.objects.all().values('id', 'name', 'bio')
        return JsonResponse(list(authors), safe=False)
    elif request.method == "POST":
        data = json.loads(request.body)
        author = Author.objects.create(name=data['name'], bio=data.get('bio', ''))
        return JsonResponse({'id': author.id, 'name': author.name, 'bio': author.bio})
    return HttpResponseNotAllowed(['GET', 'POST'])

def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    return JsonResponse({'id': author.id, 'name': author.name, 'bio': author.bio})


def book_list_create(request):
    if request.method == "GET":
        books = Book.objects.all().values('id', 'title', 'author__id', 'author__name', 'published_date', 'description')

        books_list = []
        for b in books:
            books_list.append({
                'id': b['id'],
                'title': b['title'],
                'author': {'id': b['author__id'], 'name': b['author__name']},
                'published_date': b['published_date'],
                'description': b['description'],
            })
        return JsonResponse(books_list, safe=False)
    elif request.method == "POST":
        data = json.loads(request.body)
        author = get_object_or_404(Author, pk=data['author_id'])
        book = Book.objects.create(
            title=data['title'],
            author=author,
            published_date=data['published_date'],
            description=data.get('description', '')
        )
        return JsonResponse({
            'id': book.id,
            'title': book.title,
            'author': {'id': author.id, 'name': author.name},
            'published_date': str(book.published_date),
            'description': book.description
        })
    return HttpResponseNotAllowed(['GET', 'POST'])

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return JsonResponse({
        'id': book.id,
        'title': book.title,
        'author': {'id': book.author.id, 'name': book.author.name},
        'published_date': str(book.published_date),
        'description': book.description
    })


def article_list_create(request):
    if request.method == "GET":
        articles = Article.objects.all().values('id', 'title', 'content', 'created_at')
        return JsonResponse(list(articles), safe=False)
    elif request.method == "POST":
        data = json.loads(request.body)
        article = Article.objects.create(title=data['title'], content=data['content'])
        return JsonResponse({'id': article.id, 'title': article.title, 'content': article.content, 'created_at': article.created_at})
    return HttpResponseNotAllowed(['GET', 'POST'])

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return JsonResponse({'id': article.id, 'title': article.title, 'content': article.content, 'created_at': article.created_at})


def post_list_create(request):
    if request.method == "GET":
        posts = Post.objects.all().values('id', 'title', 'content', 'created_at')
        return JsonResponse(list(posts), safe=False)
    elif request.method == "POST":
        data = json.loads(request.body)
        post = Post.objects.create(title=data['title'], content=data['content'])
        return JsonResponse({'id': post.id, 'title': post.title, 'content': post.content, 'created_at': post.created_at})
    return HttpResponseNotAllowed(['GET', 'POST'])

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return JsonResponse({'id': post.id, 'title': post.title, 'content': post.content, 'created_at': post.created_at})
