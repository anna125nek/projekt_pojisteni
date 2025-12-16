from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from pojisteni.models import Profil
from .forms import RegistraceForm

def registrace(request):
    if request.method == 'POST':
        form = RegistraceForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = form.cleaned_data["jmeno"]
            user.last_name = form.cleaned_data["prijmeni"]
            user.email = form.cleaned_data["email"]
            user.save()

            
            Profil.objects.create(
                uzivatel=user,
                jmeno=form.cleaned_data["jmeno"],
                prijmeni=form.cleaned_data["prijmeni"],
                email=form.cleaned_data["email"],
                telefon=form.cleaned_data["telefon"],
                ulice=form.cleaned_data["ulice"],
                mesto=form.cleaned_data["mesto"],
                psc=form.cleaned_data["psc"],
            )

            login(request, user)

            return redirect('pojisteni:dashboard')
    else:
        form = RegistraceForm()
    return render(request, 'uzivatele/registrace.html', {'form': form})


def prihlaseni(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('pojisteni:dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'uzivatele/prihlaseni.html', {'form': form})


def odhlaseni(request):
    logout(request)
    return redirect('pojisteni:home')
