from django import forms
from .models import Profil, Pojistka


class ProfilForm(forms.ModelForm):
    class Meta:
        model = Profil
        fields = ['jmeno', 'prijmeni', 'email', 'telefon', 'ulice', 'mesto', 'psc']
        widgets = {
            'jmeno': forms.TextInput(attrs={'class': 'form-control'}),
            'prijmeni': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefon': forms.TextInput(attrs={'class': 'form-control'}),
            'ulice': forms.TextInput(attrs={'class': 'form-control'}),
            'mesto': forms.TextInput(attrs={'class': 'form-control'}),
            'psc': forms.TextInput(attrs={'class': 'form-control'}),
        }

class PojistkaForm(forms.ModelForm):
    class Meta:
        model = Pojistka
        fields = ['typ_pojistky', 'platnost_od', 'platnost_do']  # odstranili jsme 'castka'
        widgets = {
            'typ_pojistky': forms.Select(attrs={'class': 'form-select'}),
            'platnost_od': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'platnost_do': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }



