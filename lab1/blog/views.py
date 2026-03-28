from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Article
from django.db.models import Q
from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from .models import Category, Article, Comment
from .forms import CategoryForm, ArticleForm, CommentForm

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'blog/category_list.html', {'categories': categories})

def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'blog/category_form.html', {'form': form})

def article_list(request):
    query = request.GET.get('q') 
    articles = Article.objects.all().order_by('-id')

    if query:
        articles = articles.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )

    paginator = Paginator(articles, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/article_list.html', {'page_obj': page_obj, 'query': query})

def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm()
    return render(request, 'blog/article_form.html', {'form': form})

def comment_create(request, article_id=None):
    article = None
    if article_id:
        try:
            article = Article.objects.get(id=article_id)
        except Article.DoesNotExist:
            return redirect('article_list')
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            if article:
                comment.article = article
            comment.save()
            return redirect('article_list')
    else:
        form = CommentForm()

    return render(request, 'blog/comment_form.html', {'form': form, 'article': article})