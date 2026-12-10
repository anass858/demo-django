from django.urls import path
from . import views

urlpatterns = [
    path("", views.article_list, name="list"),
    path("nouveau/", views.article_create, name="create"),
    path("article/<int:pk>/", views.article_detail, name="detail"),
    path("article/<int:pk>/supprimer/", views.article_delete, name="delete"),
    path("health/", views.health, name="health"),
]
