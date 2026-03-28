from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_create, name='category_create'),

    path('articles/', views.article_list, name='article_list'),
    path('articles/add/', views.article_create, name='article_create'),

    path('comments/add/', views.comment_create, name='comment_create'),
    path('articles/<int:article_id>/comments/add/', views.comment_create, name='comment_create_for_article'),
]