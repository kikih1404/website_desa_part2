from django.urls import path
from . import views

urlpatterns = [
    path("", views.beranda, name="beranda"),
    path("profil/", views.profil_desa, name="profil_desa"),
    path("statistik/", views.statistik, name="statistik"),

    path("berita/", views.berita_list, name="berita_list"),
    path("berita/<int:id>/", views.berita_detail, name="berita_detail"),

    path("galeri/", views.galeri_list, name="galeri_list"),
    path("galeri/<int:id>/", views.galeri_detail, name="galeri_detail"),

    path("perangkat/", views.perangkat_list, name="perangkat_list"),
    path("perangkat/<int:id>/", views.perangkat_detail, name="perangkat_detail"),

    path("potensi/", views.potensi_list, name="potensi_list"),
    path("potensi/<int:id>/", views.potensi_detail, name="potensi_detail"),

    path("wisata/", views.wisata_list, name="wisata_list"),
    path("wisata/<int:id>/", views.wisata_detail, name="wisata_detail"),

    path("umkm/", views.umkm_list, name="umkm_list"),
    path("umkm/<int:id>/", views.umkm_detail, name="umkm_detail"),

    path("apbdes/", views.apbdes, name="apbdes"),
    
    path('kontak/', views.kontak, name='kontak'),
]
