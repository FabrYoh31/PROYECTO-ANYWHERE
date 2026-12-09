from django.forms import ModelForm
from .models import Tarea
from django import forms

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'importante']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Escribe un Titulo'}),
            'descripcion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Escribe una Descripcion'}),
            'importante': forms.CheckboxInput(attrs={'class': 'form-check-input m-auto'})
        }