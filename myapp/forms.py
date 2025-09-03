from django import forms
from .models import DreamComesTrue

class DreamComesTrueForm(forms.ModelForm):
    class Meta:
        model = DreamComesTrue
        fields = "__all__"
