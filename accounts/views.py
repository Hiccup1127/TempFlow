from django.contrib.auth.forms import (
	UserCreationForm,
	AuthenticationForm,
	SetPasswordForm
)
from django.contrib.auth import login, logout, update_session_auth_hash
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import ChangeUserFields
from articles.models import Article


def login_view(request):
	template_name = 'accounts/login.html'
	form = AuthenticationForm(request, data=request.POST or None)

	if request.method=="POST":
		if form.is_valid():
			user = form.get_user()
			login(request, user)
			return redirect("home")
		else:
			messages.error(request, "Username or password is incorrect")

	context = {
		'form': form,
	}
	return render(request, template_name, context=context)

def signup_view(request):
	template_name = 'accounts/signup.html'
	form = UserCreationForm(data=request.POST or None)

	if request.method=="POST":
		if form.is_valid():
			form.save()
			return redirect("log-in")

	context = {
		'form': form,
	}
	return render(request, template_name, context=context)

@login_required
def account_view(request):
	template_name = 'accounts/account.html'
	form = ChangeUserFields(data=request.POST or None, instance=request.user)
	posts = Article.objects.filter(author=request.user).order_by('-date')

	if request.method=="POST":
		if form.is_valid():
			form.save()
			return redirect("home")

	context = {
		'form': form,
		'posts': posts
	}
	return render(request, template_name, context)

@login_required
def set_new_password(request):
	template_name = 'accounts/set_new_password.html'
	user = request.user
	form = SetPasswordForm(user, data=request.POST or None)

	if request.method=="POST":
		if form.is_valid():
			form.save()
			update_session_auth_hash(request, user)
			return redirect("account")

	context = {
		'form': form
	}
	return render(request, template_name, context)

@login_required
def logout_view(request):
	if request.method!="POST":
		messages.info(request, "Try again")
		return redirect("home")

	logout(request)
	return redirect("home")