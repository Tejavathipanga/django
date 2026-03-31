from django import forms
from my_app.models import std
class std_form(forms.ModelForm):
    class Meta:
        model=std
        fields="__all__"