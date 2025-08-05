from django.urls import path

from . import views

app_name = "encyclopedia"

urlpatterns = [
    path("", views.index, name="index"),
    path("user/", views.user, name="user"),
    path("wiki/<str:name>", views.encyclopedia, name="page"),
    path("search/", views.search, name="search"),
    path("add/", views.add, name="add"),
    path("edit/<str:name>", views.edit, name="edit"),
    path("randompage/", views.randompage, name="randompage")
]
