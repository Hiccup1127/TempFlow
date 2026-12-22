from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, UserChangeForm, SetPasswordForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import ChangeUserFields
from articles.models import Article


def login_view(request):
	template_name = 'accounts/login.html'

	if request.method=="POST":
		username = request.POST.get('username')
		password = request.POST.get('password')

		user = authenticate(request, username=username, password=password)
		if user is not None:
			login(request, user)
			return redirect("home")
		else:
			messages.info(request, "username or password is incorrect")

	form = AuthenticationForm()
	context = {
		'form': form,
	}
	return render(request, template_name, context=context)

def signup_view(request):
	template_name = 'accounts/signup.html'

	if request.method=="POST":
		form = UserCreationForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect("log-in")
		else:
			messages.info(request, form.errors)

	form = UserCreationForm()
	context = {
		'form': form,
	}
	return render(request, template_name, context=context)

@login_required
def account_view(request, user_id):
	template_name = 'accounts/account.html'

	if request.method=="POST":
		form = ChangeUserFields(request.POST, instance=request.user)
		if form.is_valid():
			user = User.objects.get(pk=user_id)
			form.save()
			login(request, user)
			return redirect("home")
		else:
			messages.info(request, form.errors)

	form = ChangeUserFields(instance=request.user)
	posts = Article.objects.filter(author=request.user)[::-1]
	context = {
		'form': form,
		'posts': posts
	}
	return render(request, template_name, context)

@login_required
def set_new_password(request, user_id):
	template_name = 'accounts/set_new_password.html'
	user = User.objects.get(id=user_id)

	if request.method=="POST":
		form = SetPasswordForm(user, request.POST)
		if form.is_valid():
			form.save()
			login(request, user)
			return redirect("account", user_id)
		else:
			messages.info(request, form.errors)

	form = SetPasswordForm(user)
	context = {
		'form': form
	}
	return render(request, template_name, context)

# @login_required
def logout_view(request):
	# if request.method=="POST":
	logout(request)
	return redirect("home")