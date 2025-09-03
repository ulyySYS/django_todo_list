from django import forms
from .models import List   # FIX

class ListForm(forms.ModelForm):
    class Meta:
        model = List   # FIX
        fields = ['item', 'completed']