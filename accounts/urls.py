from django.urls import path
from . import views

urlpatterns = [
    path("api/register/", views.register, name="register"),
    path("api/login/", views.login_user, name="login"),
    path("api/dashboard/", views.dashboard, name="dashboard"),
    path("api/logout/", views.logout_user, name="logout"),
]