from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Profil, Pojistka
from .forms import ProfilForm, PojistkaForm
from .utils import sklonuj_osloveni



def home(request):
    return render(request, "pojisteni/home.html")

@login_required
def dashboard(request):
    profil, created = Profil.objects.get_or_create(
        uzivatel=request.user,
        defaults={
            'jmeno': request.user.first_name or request.user.username,
            'prijmeni': request.user.last_name or '',
            'email': request.user.email,
            'telefon': '',
            'ulice': '',
            'mesto': '',
            'psc': '',
        }
    )

    jmeno_osloveni = sklonuj_osloveni(profil.uzivatel.first_name or profil.uzivatel.username)

   
    pojistky = Pojistka.objects.filter(profil=profil)

    return render(request, 'pojisteni/dashboard.html', {
        'profil': profil,
        'pojistky': pojistky,
        'jmeno_osloveni': jmeno_osloveni  
    })

@login_required
def profil_detail(request):
    profil = Profil.objects.get(uzivatel=request.user)
    form = ProfilForm(instance=profil)  
    return render(request, 'pojisteni/profil_detail.html', {'form': form})


@login_required
def profil_upravit(request):
    profil = get_object_or_404(Profil, uzivatel=request.user)

    if request.method == "POST":
        form = ProfilForm(request.POST, instance=profil)
        if form.is_valid():
            form.save()  
            return redirect('pojisteni:dashboard')  
    else:
        form = ProfilForm(instance=profil)  

    return render(request, 'pojisteni/upravit_profil.html', {'form': form})

@login_required
def profil_smazat(request):
    profil = get_object_or_404(Profil, uzivatel=request.user)
    if request.method == "POST":
       
        user = request.user
        profil.delete()
        user.delete()  
        return redirect('pojisteni:home')  
    return redirect('pojisteni:dashboard')



#Pojistka

#CHCI UPRAVIT, SMAZAT (stara verze projektu)
# def seznam_pojistek(request):
#     pojistky = Pojistka.objects.all()
#     return render(request, "pojisteni/seznam_pojistek.html", {"pojistky": pojistky})
#-------------



@login_required
def pridat_pojistku(request):
    profil = get_object_or_404(Profil, uzivatel=request.user)

    if request.method == "POST":
        typ = request.POST.get("typ")
        datum_od = request.POST.get("datum_od")
        datum_do = request.POST.get("datum_do")


        nova_pojistka = Pojistka(
            profil=profil,
            typ_pojistky=typ,
            platnost_od=datum_od,
            platnost_do=datum_do
        )
        nova_pojistka.save()
        
        return redirect('pojisteni:dashboard')

    return render(request, "pojisteni/pridat_pojistku.html")

@login_required
def detail_pojistky(request, id):
    pojistka = get_object_or_404(Pojistka, id=id)
    return render(request, "pojisteni/detail_pojistky.html", {"pojistka": pojistka})


@login_required
def upravit_pojistku(request, id):
    pojistka = get_object_or_404(Pojistka, id=id)
    if request.method == "POST":
        pojistka_form = PojistkaForm(request.POST, instance=pojistka)
        if pojistka_form.is_valid():
            pojistka_form.save()
            return redirect("pojisteni:dashboard")
    else:
        pojistka_form = PojistkaForm(instance=pojistka)
    return render(request, "pojisteni/upravit_pojistku.html", {"form": pojistka_form})


@login_required
def smazat_pojistku(request, id):
    pojistka = get_object_or_404(Pojistka, id=id)
    if request.method == "POST":
        pojistka.delete()
        return redirect("pojisteni:dashboard")
    





