from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from pojisteni.models import Profil

def registrace(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)

            
            Profil.objects.get_or_create(
                uzivatel=user,
                defaults={
                    "jmeno": user.first_name or "Jmeno",
                    "prijmeni": user.last_name or "Prijmeni",
                    "email": user.email or "email@example.com",
                    "telefon": "",
                    "ulice": "",
                    "mesto": "",
                    "psc": "",
                }
            )

            return redirect('pojisteni:dashboard')
    else:
        form = UserCreationForm()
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
