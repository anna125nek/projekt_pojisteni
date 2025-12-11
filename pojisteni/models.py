from django.db import models
from django.contrib.auth.models import User


class Profil(models.Model):
    uzivatel = models.OneToOneField(User, on_delete=models.CASCADE)
    jmeno = models.CharField(max_length=30)
    prijmeni = models.CharField(max_length=30)
    email = models.EmailField()
    telefon = models.CharField(max_length=14)
    ulice = models.CharField(max_length=30)
    mesto = models.CharField(max_length=30)
    psc = models.CharField(max_length=6)

    def __str__(self):
        return f"{self.jmeno} {self.prijmeni}"


class Pojistka(models.Model):
    profil = models.ForeignKey(Profil, on_delete=models.CASCADE, related_name='pojistky')
    typ_pojistky = models.CharField(max_length=30)
    platnost_od = models.DateField()
    platnost_do = models.DateField()

    def __str__(self):
        return f"{self.typ_pojistky} ({self.profil.jmeno} {self.profil.prijmeni})"
