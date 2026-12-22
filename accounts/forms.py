from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, UserChangeForm
from django.contrib.auth.models import User

class ChangeUserFields(forms.ModelForm):
	password = None

	class Meta:
		model = User
		fields = ("username", "first_name", "last_name", "email")