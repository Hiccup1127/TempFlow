from django.urls import path, include
from . import views

urlpatterns = [
	path("", views.home_view, name="home"),
	path("", include([
		path('article/new', views.create_article_view, name="article_create"),
		path('article/<url>', views.article_view, name="article"),
		path('article/<url>/update', views.update_article_view, name="article_update"),
		path('article/<url>/delete', views.delete_article_view, name="article_delete")
	]))
]