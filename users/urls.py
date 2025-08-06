from django.urls import path
from .views import edit_account


urlpatterns = [
    path('profile/edit/', edit_account, name='edit_account'),
]
