from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('course/<slug:slug>/', views.category_detail, name='category_detail'),
]
