from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("new", views.create, name="create"),
    path("papers/<int:pk>", views.detail, name="detail"),
    path("papers/<int:pk>/edit", views.edit, name="edit"),
    path("papers/<int:pk>/delete", views.delete, name="delete"),
    path("api/papers", views.api_papers, name="api_papers"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
]
