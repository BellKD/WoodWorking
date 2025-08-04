from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
]
