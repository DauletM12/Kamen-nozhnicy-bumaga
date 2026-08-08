from django.urls import path
from . import views

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('register/', views.register, name='register'),
    path('create/', views.create_article, name='create_article'),
    path('edit/<int:pk>/', views.edit_article, name='edit_article'),
    path('delete/<int:pk>/', views.delete_article, name='delete_article'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
]