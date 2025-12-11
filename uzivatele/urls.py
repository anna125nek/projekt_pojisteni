from django.urls import path
from . import views

app_name = 'uzivatele'

urlpatterns = [
    path('registrace/', views.registrace, name='registrace'),
    path('prihlaseni/', views.prihlaseni, name='prihlaseni'),
    path('odhlaseni/', views.odhlaseni, name='odhlaseni'),
]
