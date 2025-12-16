from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegistraceForm(UserCreationForm):
    username = forms.CharField(
        label="Uživatelské jméno",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    password1 = forms.CharField(
        label="Heslo",
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    password2 = forms.CharField(
        label="Potvrzení hesla",
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    jmeno = forms.CharField(
        label="Jméno",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    prijmeni = forms.CharField(
        label="Příjmení",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    telefon = forms.CharField(
        label="Telefon",
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    ulice = forms.CharField(
        label="Ulice",
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    mesto = forms.CharField(
        label="Město",
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    psc = forms.CharField(
        label="PSČ",
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "password1",
            "password2",
            "jmeno",
            "prijmeni",
            "telefon",
            "ulice",
            "mesto",
            "psc",
        )
