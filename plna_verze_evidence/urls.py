from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path('', include('pojisteni.urls')),
    path('uzivatele/', include('uzivatele.urls')),
]
