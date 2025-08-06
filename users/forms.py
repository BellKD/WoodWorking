from django import forms
from .models import CustomUser

class AccountForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ('first_name', 'last_name', 'avatar')
