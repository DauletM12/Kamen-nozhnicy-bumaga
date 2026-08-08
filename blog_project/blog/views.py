from django.shortcuts import render
from .models import Article
from .forms import RegisterForm, ArticleForm, CommentForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .forms import ArticleForm
from django.shortcuts import get_object_or_404


def article_list(request):
    query = request.GET.get('q')

    if query:
        articles = Article.objects.filter(title__icontains=query)
    else:
        articles = Article.objects.all()

    return render(request, 'article_list.html', {
        'articles': articles,
    })

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

@login_required
def create_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)

        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()

            return redirect('article_list')

    else:
        form = ArticleForm()

    return render(request, 'create_article.html', {
        'form': form
    })

@login_required
def edit_article(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.user != article.author:
        return redirect('article_list')

    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)

        if form.is_valid():
            form.save()
            return redirect('article_list')

    else:
        form = ArticleForm(instance=article)

    return render(request, 'edit_article.html', {
        'form': form
    })

@login_required
def delete_article(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.user != article.author:
        return redirect('article_list')

    article.delete()

    return redirect('article_list')

@login_required
def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.method == 'POST':
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.author = request.user
            comment.save()

            return redirect('article_detail', pk=pk)

    else:
        form = CommentForm()

    return render(request, 'article_detail.html', {
        'article': article,
        'form': form,
    })