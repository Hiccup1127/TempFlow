from django.contrib.auth.models import User
from django.db import models


class Article(models.Model):
	url = models.CharField(max_length=10, unique=True)
	image = models.FileField(blank=True)
	title = models.CharField(max_length=30)
	text = models.TextField(max_length=1000, blank=True)
	date = models.DateField(auto_now_add=True)
	author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

	def __str__(self):
		return self.url