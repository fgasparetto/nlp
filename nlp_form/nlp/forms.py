from django import forms
from .models import NLPForm

class NLPFormForm(forms.ModelForm):
    class Meta:
        model = NLPForm
        fields = ['context', 'question']

