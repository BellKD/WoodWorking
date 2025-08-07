from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('course/<int:pk>/', views.category_detail, name='category_detail'),
    path('performances/', views.performance_list, name='performance_list'),
    path('performances/<int:pk>/', views.performance_detail, name='performance_detail'),
    path('performances/add/', views.performance_create, name='performance_create'),
    path('performances/<int:pk>/edit/', views.performance_update, name='performance_update'),
    path('performances/<int:pk>/delete/', views.performance_delete, name='performance_delete'),
]
