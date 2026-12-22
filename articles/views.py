from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Article
from .forms import ArticleForm

from django.contrib import messages

def home_view(request):
	template_name = 'articles/index.html'
	posts = Article.objects.filter()[::-1]

	context = {
		'posts':posts
	}
	return render(request, template_name, context=context)

@login_required
def create_article_view(request):
	template_name = 'articles/article_create.html'

	if request.method=="POST":
		form = ArticleForm(request.POST)
		if form.is_valid():
			post = form.save(commit=False)
			post.author = request.user
			post.save()
			return redirect("home")
		else:
			print(form.errors())

	form = ArticleForm()
	context = {
		'form': form,
	}
	return render(request, template_name, context=context)

@login_required
def update_article_view(request, url):
	template_name = 'articles/article_update.html'
	article = get_object_or_404(Article, url=url, author=request.user)

	if request.method=="POST":
		form = ArticleForm(request.POST, instance=article)
		if form.is_valid():
			form.save()
			return redirect("home")
		else:
			print(form.errors())

	form = ArticleForm(instance=article)
	context = {
		'form': form,
	}
	return render(request, template_name, context=context)

def article_view(request, url):
	template_name = 'articles/article.html'
	article = Article.objects.get(url=url)

	context = {
		'post':article
	}
	return render(request, template_name, context=context)

@login_required
def delete_article_view(request, url):
	if request.method!="POST":
		return redirect("article", url)

	article = Article.objects.get(url=url)
	if request.user!=article.author:
		messages.info(request, "You're not allowed to do that. you butt.")
		return redirect("account", request.user.pk)

	article.delete()
	return redirect("home")	