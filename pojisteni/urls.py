from django.urls import path
from . import views

app_name = "pojisteni"

urlpatterns = [
   
   # Domovská stránka
    path("", views.home, name="home"),
    path('dashboard/', views.dashboard, name='dashboard'),

    path("profil/", views.profil_detail, name="profil_detail"),
    path('profil/upravit/', views.profil_upravit, name='profil_upravit'),
    path('profil/smazat/', views.profil_smazat, name='profil_smazat'),


    # Pojistka 
    # path("pojistka/", views.seznam_pojistek, name="seznam_pojistek"),
    path("pojistka/<int:id>/", views.detail_pojistky, name="detail_pojistky"),
    path("pojistka/pridat/", views.pridat_pojistku, name="pridat_pojistku"),
    path("pojistka/<int:id>/upravit/", views.upravit_pojistku, name="upravit_pojistku"),
    path("pojistka/<int:id>/smazat/", views.smazat_pojistku, name="smazat_pojistku"),
]

