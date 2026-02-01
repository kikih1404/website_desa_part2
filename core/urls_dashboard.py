from django.urls import path
from . import views_dashboard as views

urlpatterns = [

    # =====================================================
    # DASHBOARD UTAMA
    # =====================================================
    path("", views.admin_dashboard, name="admin_dashboard"),

    # =====================================================
    # PROFIL DESA (SATU PINTU)
    # =====================================================
    path("profil-desa/", views.profil_desa_dashboard, name="dashboard_profil_desa"),

    path("profil/tambah/", views.profil_tambah, name="dashboard_profil_tambah"),
    path("profil/edit/<int:id>/", views.profil_edit, name="dashboard_profil_edit"),
    path("profil/hapus/<int:id>/", views.profil_hapus, name="dashboard_profil_hapus"),

    path("pengaturan/tambah/", views.pengaturan_tambah, name="dashboard_pengaturan_tambah"),
    path("pengaturan/edit/<int:id>/", views.pengaturan_edit, name="dashboard_pengaturan_edit"),
    path("pengaturan/hapus/<int:id>/", views.pengaturan_hapus, name="dashboard_pengaturan_hapus"),

    path("visimisi/tambah/", views.visimisi_tambah, name="dashboard_visimisi_tambah"),
    path("visimisi/edit/<int:id>/", views.visimisi_edit, name="dashboard_visimisi_edit"),
    path("visimisi/hapus/<int:id>/", views.visimisi_hapus, name="dashboard_visimisi_hapus"),

    path("geografis/tambah/", views.geografis_tambah, name="dashboard_geografis_tambah"),
    path("geografis/edit/<int:id>/", views.geografis_edit, name="dashboard_geografis_edit"),
    path("geografis/hapus/<int:id>/", views.geografis_hapus, name="dashboard_geografis_hapus"),

    path("struktur/tambah/", views.struktur_tambah, name="dashboard_struktur_tambah"),
    path("struktur/edit/<int:id>/", views.struktur_edit, name="dashboard_struktur_edit"),
    path("struktur/hapus/<int:id>/", views.struktur_hapus, name="dashboard_struktur_hapus"),

    path("peta/tambah/", views.peta_tambah, name="dashboard_peta_tambah"),
    path("peta/edit/<int:id>/", views.peta_edit, name="dashboard_peta_edit"),
    path("peta/hapus/<int:id>/", views.peta_hapus, name="dashboard_peta_hapus"),

    # =====================================================
    # PENGADUAN
    # =====================================================
    path("pengaduan/", views.pengaduan_list, name="dashboard_pengaduan_list"),
    path("pengaduan/<int:pk>/", views.pengaduan_detail, name="dashboard_pengaduan_detail"),
    path("pengaduan/<int:pk>/edit/", views.pengaduan_update_status, name="dashboard_pengaduan_edit"),
    path("pengaduan/<int:pk>/hapus/", views.pengaduan_hapus, name="dashboard_pengaduan_hapus"),

    # =====================================================
    # BERITA
    # =====================================================
    path("berita/", views.berita_list, name="dashboard_berita_list"),
    path("berita/tambah/", views.berita_tambah, name="dashboard_berita_tambah"),
    path("berita/edit/<int:id>/", views.berita_edit, name="dashboard_berita_edit"),
    path("berita/hapus/<int:id>/", views.berita_hapus, name="dashboard_berita_hapus"),

    # =====================================================
    # GALERI
    # =====================================================
    path("galeri/", views.galeri_list, name="dashboard_galeri_list"),
    path("galeri/tambah/", views.galeri_tambah, name="dashboard_galeri_tambah"),
    path("galeri/edit/<int:id>/", views.galeri_edit, name="dashboard_galeri_edit"),
    path("galeri/hapus/<int:id>/", views.galeri_hapus, name="dashboard_galeri_hapus"),

    # =====================================================
    # UMKM
    # =====================================================
    path("umkm/", views.umkm_list, name="dashboard_umkm_list"),
    path("umkm/tambah/", views.umkm_tambah, name="dashboard_umkm_tambah"),
    path("umkm/edit/<int:id>/", views.umkm_edit, name="dashboard_umkm_edit"),
    path("umkm/hapus/<int:id>/", views.umkm_hapus, name="dashboard_umkm_hapus"),

    # =====================================================
    # WISATA
    # =====================================================
    path("wisata/", views.wisata_list, name="dashboard_wisata_list"),
    path("wisata/tambah/", views.wisata_tambah, name="dashboard_wisata_tambah"),
    path("wisata/edit/<int:id>/", views.wisata_edit, name="dashboard_wisata_edit"),
    path("wisata/hapus/<int:id>/", views.wisata_hapus, name="dashboard_wisata_hapus"),

    # =====================================================
    # POTENSI DESA
    # =====================================================
    path("potensi/", views.potensi_list, name="dashboard_potensi_list"),
    path("potensi/tambah/", views.potensi_tambah, name="dashboard_potensi_tambah"),
    path("potensi/edit/<int:id>/", views.potensi_edit, name="dashboard_potensi_edit"),
    path("potensi/hapus/<int:id>/", views.potensi_hapus, name="dashboard_potensi_hapus"),

    # =====================================================
    # PERANGKAT DESA
    # =====================================================
    path("perangkat/", views.perangkat_list, name="dashboard_perangkat_list"),
    path("perangkat/tambah/", views.perangkat_tambah, name="dashboard_perangkat_tambah"),
    path("perangkat/edit/<int:id>/", views.perangkat_edit, name="dashboard_perangkat_edit"),
    path("perangkat/hapus/<int:id>/", views.perangkat_hapus, name="dashboard_perangkat_hapus"),

    # =====================================================
    # APBDES
    # =====================================================
    path("apbdes/", views.apbdes_list, name="dashboard_apbdes_list"),

    path("apbdes/pendapatan/", views.apbd_pendapatan_list, name="dashboard_apbd_pendapatan_list"),
    path("apbdes/pendapatan/tambah/", views.apbd_pendapatan_tambah, name="dashboard_apbd_pendapatan_tambah"),
    path("apbdes/pendapatan/edit/<int:id>/", views.apbd_pendapatan_edit, name="dashboard_apbd_pendapatan_edit"),
    path("apbdes/pendapatan/hapus/<int:id>/", views.apbd_pendapatan_hapus, name="dashboard_apbd_pendapatan_hapus"),

    path("apbdes/belanja/", views.apbd_belanja_list, name="dashboard_apbd_belanja_list"),
    path("apbdes/belanja/tambah/", views.apbd_belanja_tambah, name="dashboard_apbd_belanja_tambah"),
    path("apbdes/belanja/edit/<int:id>/", views.apbd_belanja_edit, name="dashboard_apbd_belanja_edit"),
    path("apbdes/belanja/hapus/<int:id>/", views.apbd_belanja_hapus, name="dashboard_apbd_belanja_hapus"),

    # =====================================================
    # STATISTIK
    # =====================================================
    path("statistik/", views.statistik_list, name="dashboard_statistik_list"),

    path("statistik/penduduk/tambah/", views.penduduk_tambah, name="dashboard_penduduk_tambah"),
    path("statistik/penduduk/edit/<int:id>/", views.penduduk_edit, name="dashboard_penduduk_edit"),
    path("statistik/penduduk/hapus/<int:id>/", views.penduduk_hapus, name="dashboard_penduduk_hapus"),

    path("statistik/dusun/tambah/", views.dusun_tambah, name="dashboard_dusun_tambah"),
    path("statistik/dusun/edit/<int:id>/", views.dusun_edit, name="dashboard_dusun_edit"),
    path("statistik/dusun/hapus/<int:id>/", views.dusun_hapus, name="dashboard_dusun_hapus"),

    path("statistik/pekerjaan/tambah/", views.pekerjaan_tambah, name="dashboard_pekerjaan_tambah"),
    path("statistik/pekerjaan/edit/<int:id>/", views.pekerjaan_edit, name="dashboard_pekerjaan_edit"),
    path("statistik/pekerjaan/hapus/<int:id>/", views.pekerjaan_hapus, name="dashboard_pekerjaan_hapus"),
]
