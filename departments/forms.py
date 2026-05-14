from django import forms
from .models import colleges


class collegesForm(forms.Form):
    colleges = forms.ModelChoiceField(queryset=colleges.objects.all(),label=  'Select a program')







    

    
