from django.urls import path, include
from . import views

urlpatterns = [
	path('login/', views.login_view, name="log-in"),
	path('signup/', views.signup_view, name="sign-up"),
	path('logout/', views.logout_view, name="log-out"),
	path('<user_id>', views.account_view, name="account"),
	path('<user_id>/set_new_password',
		views.set_new_password,
		name="set-new-password")
]