from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ArticleForm
from .models import Article


def article_list(request):
    q = request.GET.get("q", "").strip()
    articles = Article.objects.filter(title__icontains=q) if q else Article.objects.all()
    return render(request, "blog/list.html", {"articles": articles, "q": q})


def article_detail(request, pk):
    return render(request, "blog/detail.html", {"article": get_object_or_404(Article, pk=pk)})


def article_create(request):
    form = ArticleForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        article = form.save()
        messages.success(request, "Article publié !")
        return redirect("detail", pk=article.pk)
    return render(request, "blog/form.html", {"form": form})


def article_delete(request, pk):
    if request.method == "POST":
        get_object_or_404(Article, pk=pk).delete()
        messages.info(request, "Article supprimé.")
    return redirect("list")


def health(request):
    return JsonResponse({"status": "ok", "articles": Article.objects.count()})
