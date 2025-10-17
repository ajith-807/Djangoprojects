from django import forms
from app1.models import MovieDetail
class MovieForm(forms.ModelForm):
    class Meta:
        model=MovieDetail
        fields='__all__'