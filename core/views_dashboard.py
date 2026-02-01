from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import (
    Berita, Galeri, UMKM, Wisata, Potensi, PerangkatDesa,Penduduk,PengaturanDesa, VisiMisi, LetakGeografis,  APBDSummary,
    StrukturOrganisasi, PetaAdministratif, ProfilDesa, Pengaduan, DusunStats, PekerjaanStats, APBDPendapatan, APBDBelanja,
)
from .decorators import staff_required


# =========================================================
# DASHBOARD
# =========================================================
@staff_required
def admin_dashboard(request):
    context = {
        "total_berita": Berita.objects.count(),
        "total_umkm": UMKM.objects.count(),
        "total_wisata": Wisata.objects.count(),
        "total_galeri": Galeri.objects.count(),
        "berita_terbaru": Berita.objects.order_by("-tanggal")[:5],
        "umkm_terbaru": UMKM.objects.order_by("-id")[:5],
        "wisata_terbaru": Wisata.objects.order_by("-id")[:5],
    }
    return render(request, "dashboard/admin_dashboard.html", context)

# ================= PROFIL DESA DASHBOARD =================
@staff_required
def profil_desa_dashboard(request):
    context = {
        "profil": ProfilDesa.objects.first(),
        "pengaturan": PengaturanDesa.objects.first(),
        "visi_misi": VisiMisi.objects.first(),
        "geografis": LetakGeografis.objects.first(),
        "struktur_list": StrukturOrganisasi.objects.all(),
        "peta_list": PetaAdministratif.objects.all(),
    }
    return render(request, "dashboard/profil_desa/list.html", context)


# ================= PROFIL DESA =================
@staff_required
def profil_tambah(request):
    if request.method == "POST":
        ProfilDesa.objects.create(
            nama_desa=request.POST.get("nama_desa"),
            nama_kepala=request.POST.get("nama_kepala"),
            sambutan=request.POST.get("sambutan"),
            foto=request.FILES.get("foto"),
        )
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/profil/tambah.html")


@staff_required
def profil_edit(request, id):
    data = get_object_or_404(ProfilDesa, id=id)

    if request.method == "POST":
        data.nama_desa = request.POST.get("nama_desa")
        data.nama_kepala = request.POST.get("nama_kepala")
        data.sambutan = request.POST.get("sambutan")
        if request.FILES.get("foto"):
            data.foto = request.FILES.get("foto")
        data.save()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/profil/edit.html", {"data": data})


@staff_required
def profil_hapus(request, id):
    data = get_object_or_404(ProfilDesa, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/profil/hapus.html", {"data": data})



# ================= PENGATURAN DESA =================
@staff_required
def pengaturan_tambah(request):
    if request.method == "POST":
        PengaturanDesa.objects.create(
            nama_desa=request.POST.get("nama_desa"),
            deskripsi_singkat=request.POST.get("deskripsi_singkat"),
            alamat_singkat=request.POST.get("alamat_singkat"),
            alamat_lengkap=request.POST.get("alamat_lengkap"),
            telepon=request.POST.get("telepon"),
            email=request.POST.get("email"),
            link_facebook=request.POST.get("link_facebook"),
            link_instagram=request.POST.get("link_instagram"),
            link_whatsapp=request.POST.get("link_whatsapp"),
            embed_peta=request.POST.get("embed_peta"),
            pembuat=request.user.username,
        )
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/pengaturan/tambah.html")


@staff_required
def pengaturan_edit(request, id):
    data = get_object_or_404(PengaturanDesa, id=id)

    if request.method == "POST":
        for field in [
            "nama_desa", "deskripsi_singkat", "alamat_singkat",
            "alamat_lengkap", "telepon", "email",
            "link_facebook", "link_instagram", "link_whatsapp", "embed_peta"
        ]:
            setattr(data, field, request.POST.get(field))
        data.save()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/pengaturan/edit.html", {"data": data})


@staff_required
def pengaturan_hapus(request, id):
    data = get_object_or_404(PengaturanDesa, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/pengaturan/hapus.html", {"data": data})



# ================= VISI MISI =================
@staff_required
def visimisi_tambah(request):
    if request.method == "POST":
        VisiMisi.objects.create(
            visi=request.POST.get("visi"),
            misi=request.POST.get("misi"),
        )
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/visimisi/tambah.html")


@staff_required
def visimisi_edit(request, id):
    data = get_object_or_404(VisiMisi, id=id)

    if request.method == "POST":
        data.visi = request.POST.get("visi")
        data.misi = request.POST.get("misi")
        data.save()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/visimisi/edit.html", {"data": data})


@staff_required
def visimisi_hapus(request, id):
    data = get_object_or_404(VisiMisi, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/visimisi/hapus.html", {"data": data})



# ================= LETAK GEOGRAFIS =================
@staff_required
def geografis_tambah(request):
    if request.method == "POST":
        LetakGeografis.objects.create(
            deskripsi=request.POST.get("deskripsi"),
            link_maps=request.POST.get("link_maps"),
        )
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/geografis/tambah.html")


@staff_required
def geografis_edit(request, id):
    data = get_object_or_404(LetakGeografis, id=id)

    if request.method == "POST":
        data.deskripsi = request.POST.get("deskripsi")
        data.link_maps = request.POST.get("link_maps")
        data.save()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/geografis/edit.html", {"data": data})


@staff_required
def geografis_hapus(request, id):
    data = get_object_or_404(LetakGeografis, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/geografis/hapus.html", {"data": data})



# ================= STRUKTUR ORGANISASI =================
@staff_required
def struktur_tambah(request):
    if request.method == "POST":
        StrukturOrganisasi.objects.create(
            judul=request.POST.get("judul"),
            file_struktur=request.FILES.get("file_struktur"),
        )
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/struktur/tambah.html")


@staff_required
def struktur_edit(request, id):
    data = get_object_or_404(StrukturOrganisasi, id=id)

    if request.method == "POST":
        data.judul = request.POST.get("judul")
        if request.FILES.get("file_struktur"):
            data.file_struktur = request.FILES.get("file_struktur")
        data.save()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/struktur/edit.html", {"data": data})


@staff_required
def struktur_hapus(request, id):
    data = get_object_or_404(StrukturOrganisasi, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/struktur/hapus.html", {"data": data})


# ================= PETA ADMINISTRATIF =================
@staff_required
def peta_tambah(request):
    if request.method == "POST":
        PetaAdministratif.objects.create(
            judul=request.POST.get("judul"),
            file_peta=request.FILES.get("file_peta"),
        )
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/peta/tambah.html")


@staff_required
def peta_edit(request, id):
    data = get_object_or_404(PetaAdministratif, id=id)

    if request.method == "POST":
        data.judul = request.POST.get("judul")
        if request.FILES.get("file_peta"):
            data.file_peta = request.FILES.get("file_peta")
        data.save()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/peta/edit.html", {"data": data})


@staff_required
def peta_hapus(request, id):
    data = get_object_or_404(PetaAdministratif, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_profil_desa")

    return render(request, "dashboard/profil_desa/peta/hapus.html", {"data": data})


# =========================
# LIST PENGADUAN
# =========================
@staff_required
def pengaduan_list(request):
    data_pengaduan = Pengaduan.objects.all().order_by("-created_at")
    return render(request, "dashboard/pengaduan/list.html", {
        "data_pengaduan": data_pengaduan
    })


# =========================
# DETAIL PENGADUAN
# =========================
@staff_required
def pengaduan_detail(request, pk):
    pengaduan = get_object_or_404(Pengaduan, pk=pk)
    return render(request, "dashboard/pengaduan/detail.html", {
        "pengaduan": pengaduan
    })


# =========================
# UPDATE STATUS PENGADUAN
# =========================
@staff_required
def pengaduan_update_status(request, pk):
    pengaduan = get_object_or_404(Pengaduan, pk=pk)

    if request.method == "POST":
        pengaduan.status = request.POST.get("status")
        pengaduan.save()
        return redirect("dashboard_pengaduan_list")

    return render(request, "dashboard/pengaduan/edit.html", {
        "pengaduan": pengaduan
    })


# =========================
# HAPUS PENGADUAN
# =========================
@staff_required
def pengaduan_hapus(request, pk):
    pengaduan = get_object_or_404(Pengaduan, pk=pk)

    if request.method == "POST":
        pengaduan.delete()
        return redirect("dashboard_pengaduan_list")

    return render(request, "dashboard/pengaduan/hapus.html", {
        "pengaduan": pengaduan
    })


# =========================================================
# BERITA
# =========================================================
@staff_required
def berita_list(request):
    data = Berita.objects.order_by("-tanggal")
    return render(request, "dashboard/berita/list.html", {"data": data})


@staff_required
def berita_tambah(request):
    if request.method == "POST":
        Berita.objects.create(
            judul=request.POST.get("judul"),
            isi=request.POST.get("isi"),
            kategori=request.POST.get("kategori"),
            gambar=request.FILES.get("gambar"),
            penulis=request.user.username,
            tanggal=request.POST.get("tanggal") or timezone.now(),
        )
        return redirect("dashboard_berita_list")

    return render(request, "dashboard/berita/tambah.html")


@staff_required
def berita_edit(request, id):
    berita = get_object_or_404(Berita, id=id)

    if request.method == "POST":
        berita.judul = request.POST.get("judul")
        berita.isi = request.POST.get("isi")
        berita.kategori = request.POST.get("kategori")
        berita.tanggal = request.POST.get("tanggal")
        if request.FILES.get("gambar"):
            berita.gambar = request.FILES.get("gambar")
        berita.save()
        return redirect("dashboard_berita_list")

    return render(request, "dashboard/berita/edit.html", {"data": berita})


@staff_required
def berita_hapus(request, id):
    berita = get_object_or_404(Berita, id=id)

    if request.method == "POST":
        berita.delete()
        return redirect("dashboard_berita_list")

    return render(request, "dashboard/berita/hapus.html", {"data": berita})


# =========================================================
# GALERI
# =========================================================
@staff_required
def galeri_list(request):
    data = Galeri.objects.order_by("-tanggal")
    return render(request, "dashboard/galeri/list.html", {"data": data})


@staff_required
def galeri_tambah(request):
    if request.method == "POST":
        Galeri.objects.create(
            judul=request.POST.get("judul"),
            keterangan=request.POST.get("keterangan"),
            tipe=request.POST.get("tipe"),
            file=request.FILES.get("file"),
            link=request.POST.get("link"),
            tanggal=request.POST.get("tanggal") or timezone.now(),
        )
        return redirect("dashboard_galeri_list")

    return render(request, "dashboard/galeri/tambah.html")


@staff_required
def galeri_edit(request, id):
    galeri = get_object_or_404(Galeri, id=id)

    if request.method == "POST":
        galeri.judul = request.POST.get("judul")
        galeri.keterangan = request.POST.get("keterangan")
        galeri.tipe = request.POST.get("tipe")
        if request.FILES.get("file"):
            galeri.file = request.FILES.get("file")
        galeri.link = request.POST.get("link")
        galeri.tanggal = request.POST.get("tanggal")
        galeri.save()
        return redirect("dashboard_galeri_list")

    return render(request, "dashboard/galeri/edit.html", {"data": galeri})


@staff_required
def galeri_hapus(request, id):
    galeri = get_object_or_404(Galeri, id=id)

    if request.method == "POST":
        galeri.delete()
        return redirect("dashboard_galeri_list")

    return render(request, "dashboard/galeri/hapus.html", {"data": galeri})


# =========================================================
# UMKM
# =========================================================
@staff_required
def umkm_list(request):
    data = UMKM.objects.all()
    return render(request, "dashboard/umkm/list.html", {"data": data})


@staff_required
def umkm_tambah(request):
    if request.method == "POST":
        UMKM.objects.create(
            nama_produk=request.POST.get("nama_produk"),
            deskripsi=request.POST.get("deskripsi"),
            harga=request.POST.get("harga") or 0,
            nama_penjual=request.POST.get("nama_penjual"),
            kontak_penjual=request.POST.get("kontak_penjual"),
            gambar=request.FILES.get("gambar"),
        )
        return redirect("dashboard_umkm_list")

    return render(request, "dashboard/umkm/tambah.html")


@staff_required
def umkm_edit(request, id):
    umkm = get_object_or_404(UMKM, id=id)

    if request.method == "POST":
        umkm.nama_produk = request.POST.get("nama_produk")
        umkm.deskripsi = request.POST.get("deskripsi")
        umkm.harga = request.POST.get("harga") or 0
        umkm.nama_penjual = request.POST.get("nama_penjual")
        umkm.kontak_penjual = request.POST.get("kontak_penjual")
        if request.FILES.get("gambar"):
            umkm.gambar = request.FILES.get("gambar")
        umkm.save()
        return redirect("dashboard_umkm_list")

    return render(request, "dashboard/umkm/edit.html", {"data": umkm})


@staff_required
def umkm_hapus(request, id):
    umkm = get_object_or_404(UMKM, id=id)

    if request.method == "POST":
        umkm.delete()
        return redirect("dashboard_umkm_list")

    return render(request, "dashboard/umkm/hapus.html", {"data": umkm})


# =========================================================
# WISATA
# =========================================================
@staff_required
def wisata_list(request):
    data = Wisata.objects.order_by("-tanggal")
    return render(request, "dashboard/wisata/list.html", {"data": data})


@staff_required
def wisata_tambah(request):
    if request.method == "POST":
        Wisata.objects.create(
            nama=request.POST.get("nama"),
            deskripsi=request.POST.get("deskripsi"),
            gambar=request.FILES.get("gambar"),
            tanggal=request.POST.get("tanggal") or timezone.now(),
        )
        return redirect("dashboard_wisata_list")

    return render(request, "dashboard/wisata/tambah.html")


@staff_required
def wisata_edit(request, id):
    wisata = get_object_or_404(Wisata, id=id)

    if request.method == "POST":
        wisata.nama = request.POST.get("nama")
        wisata.deskripsi = request.POST.get("deskripsi")
        if request.FILES.get("gambar"):
            wisata.gambar = request.FILES.get("gambar")
        wisata.tanggal = request.POST.get("tanggal")
        wisata.save()
        return redirect("dashboard_wisata_list")

    return render(request, "dashboard/wisata/edit.html", {"data": wisata})


@staff_required
def wisata_hapus(request, id):
    wisata = get_object_or_404(Wisata, id=id)

    if request.method == "POST":
        wisata.delete()
        return redirect("dashboard_wisata_list")

    return render(request, "dashboard/wisata/hapus.html", {"data": wisata})


# =========================================================
# POTENSI
# =========================================================
@staff_required
def potensi_list(request):
    data = Potensi.objects.all()
    return render(request, "dashboard/potensi/list.html", {"data": data})


@staff_required
def potensi_tambah(request):
    if request.method == "POST":
        Potensi.objects.create(
            judul=request.POST.get("judul"),
            deskripsi=request.POST.get("deskripsi"),
            gambar=request.FILES.get("gambar"),
        )
        return redirect("dashboard_potensi_list")

    return render(request, "dashboard/potensi/tambah.html")


@staff_required
def potensi_edit(request, id):
    potensi = get_object_or_404(Potensi, id=id)

    if request.method == "POST":
        potensi.judul = request.POST.get("judul")
        potensi.deskripsi = request.POST.get("deskripsi")
        if request.FILES.get("gambar"):
            potensi.gambar = request.FILES.get("gambar")
        potensi.save()
        return redirect("dashboard_potensi_list")

    return render(request, "dashboard/potensi/edit.html", {"data": potensi})


@staff_required
def potensi_hapus(request, id):
    potensi = get_object_or_404(Potensi, id=id)

    if request.method == "POST":
        potensi.delete()
        return redirect("dashboard_potensi_list")

    return render(request, "dashboard/potensi/hapus.html", {"data": potensi})


# =========================================================
# PERANGKAT DESA
# =========================================================
@staff_required
def perangkat_list(request):
    data = PerangkatDesa.objects.all()
    return render(request, "dashboard/perangkat/list.html", {"data": data})


@staff_required
def perangkat_tambah(request):
    if request.method == "POST":
        PerangkatDesa.objects.create(
            nama=request.POST.get("nama"),
            jabatan=request.POST.get("jabatan"),
            foto=request.FILES.get("foto"),
        )
        return redirect("dashboard_perangkat_list")

    return render(request, "dashboard/perangkat/tambah.html")


@staff_required
def perangkat_edit(request, id):
    perangkat = get_object_or_404(PerangkatDesa, id=id)

    if request.method == "POST":
        perangkat.nama = request.POST.get("nama")
        perangkat.jabatan = request.POST.get("jabatan")
        if request.FILES.get("foto"):
            perangkat.foto = request.FILES.get("foto")
        perangkat.save()
        return redirect("dashboard_perangkat_list")

    return render(request, "dashboard/perangkat/edit.html", {"data": perangkat})


@staff_required
def perangkat_hapus(request, id):
    perangkat = get_object_or_404(PerangkatDesa, id=id)

    if request.method == "POST":
        perangkat.delete()
        return redirect("dashboard_perangkat_list")

    return render(request, "dashboard/perangkat/hapus.html", {"data": perangkat})


# =========================================================
# APBDES (PENDAPATAN + BELANJA + SUMMARY)
# =========================================================
from django.db import models


def update_apbd_summary(tahun):
    total_pendapatan = (
        APBDPendapatan.objects
        .filter(tahun=tahun)
        .aggregate(total=models.Sum("jumlah"))["total"] or 0
    )

    total_belanja = (
        APBDBelanja.objects
        .filter(tahun=tahun)
        .aggregate(total=models.Sum("jumlah"))["total"] or 0
    )

    summary, _ = APBDSummary.objects.get_or_create(
        tahun=tahun,
        defaults={
            "pendapatan": total_pendapatan,
            "belanja": total_belanja,
        }
    )

    summary.pendapatan = total_pendapatan
    summary.belanja = total_belanja
    summary.save()


# =========================
# APBD SUMMARY (REKAP)
# =========================
@staff_required
def apbdes_list(request):
    data = APBDSummary.objects.order_by("-tahun")
    return render(request, "dashboard/apbdes/list.html", {"data": data})


# =========================
# APBD PENDAPATAN
# =========================
@staff_required
def apbd_pendapatan_list(request):
    data = APBDPendapatan.objects.order_by("-tahun", "sumber")
    return render(request, "dashboard/apbdes/pendapatan/list.html", {"data": data})


@staff_required
def apbd_pendapatan_tambah(request):
    if request.method == "POST":
        tahun = request.POST.get("tahun")

        APBDPendapatan.objects.create(
            tahun=tahun,
            sumber=request.POST.get("sumber"),
            jumlah=request.POST.get("jumlah"),
        )

        update_apbd_summary(tahun)
        return redirect("dashboard_apbd_pendapatan_list")

    return render(request, "dashboard/apbdes/pendapatan/tambah.html")


@staff_required
def apbd_pendapatan_edit(request, id):
    data = get_object_or_404(APBDPendapatan, id=id)

    if request.method == "POST":
        data.tahun = request.POST.get("tahun")
        data.sumber = request.POST.get("sumber")
        data.jumlah = request.POST.get("jumlah")
        data.save()

        update_apbd_summary(data.tahun)
        return redirect("dashboard_apbd_pendapatan_list")

    return render(
        request,
        "dashboard/apbdes/pendapatan/edit.html",
        {"data": data}
    )


@staff_required
def apbd_pendapatan_hapus(request, id):
    data = get_object_or_404(APBDPendapatan, id=id)
    tahun = data.tahun

    if request.method == "POST":
        data.delete()
        update_apbd_summary(tahun)
        return redirect("dashboard_apbd_pendapatan_list")

    return render(
        request,
        "dashboard/apbdes/pendapatan/hapus.html",
        {"data": data}
    )


# =========================
# APBD BELANJA
# =========================
@staff_required
def apbd_belanja_list(request):
    data = APBDBelanja.objects.order_by("-tahun", "bidang")
    return render(request, "dashboard/apbdes/belanja/list.html", {"data": data})


@staff_required
def apbd_belanja_tambah(request):
    if request.method == "POST":
        tahun = request.POST.get("tahun")

        APBDBelanja.objects.create(
            tahun=tahun,
            bidang=request.POST.get("bidang"),
            jumlah=request.POST.get("jumlah"),
            persentase=request.POST.get("persentase"),
        )

        update_apbd_summary(tahun)
        return redirect("dashboard_apbd_belanja_list")

    return render(request, "dashboard/apbdes/belanja/tambah.html")


@staff_required
def apbd_belanja_edit(request, id):
    data = get_object_or_404(APBDBelanja, id=id)

    if request.method == "POST":
        data.tahun = request.POST.get("tahun")
        data.bidang = request.POST.get("bidang")
        data.jumlah = request.POST.get("jumlah")
        data.persentase = request.POST.get("persentase")
        data.save()

        update_apbd_summary(data.tahun)
        return redirect("dashboard_apbd_belanja_list")

    return render(
        request,
        "dashboard/apbdes/belanja/edit.html",
        {"data": data}
    )


@staff_required
def apbd_belanja_hapus(request, id):
    data = get_object_or_404(APBDBelanja, id=id)
    tahun = data.tahun

    if request.method == "POST":
        data.delete()
        update_apbd_summary(tahun)
        return redirect("dashboard_apbd_belanja_list")

    return render(
        request,
        "dashboard/apbdes/belanja/hapus.html",
        {"data": data}
    )


# =====================================================
# STATISTIK - HALAMAN UTAMA
# =====================================================
@staff_required
def statistik_list(request):
    penduduk = Penduduk.objects.order_by("-tahun")
    dusun = DusunStats.objects.order_by("-tahun")
    pekerjaan = PekerjaanStats.objects.order_by("-tahun")

    context = {
        "penduduk": penduduk,
        "dusun": dusun,
        "pekerjaan": pekerjaan,
    }
    return render(request, "dashboard/statistik/list.html", context)


# =====================================================
# PENDUDUK
# =====================================================
@staff_required
def penduduk_tambah(request):
    if request.method == "POST":
        Penduduk.objects.create(
            tahun=request.POST.get("tahun"),
            total=request.POST.get("total"),
            laki=request.POST.get("laki"),
            perempuan=request.POST.get("perempuan"),
            kk=request.POST.get("kk"),
        )
        return redirect("dashboard_statistik_list")

    return render(request, "dashboard/statistik/penduduk/tambah.html")


@staff_required
def penduduk_edit(request, id):
    data = get_object_or_404(Penduduk, id=id)

    if request.method == "POST":
        data.tahun = request.POST.get("tahun")
        data.total = request.POST.get("total")
        data.laki = request.POST.get("laki")
        data.perempuan = request.POST.get("perempuan")
        data.kk = request.POST.get("kk")
        data.save()
        return redirect("dashboard_statistik_list")

    return render(
        request,
        "dashboard/statistik/penduduk/edit.html",
        {"data": data}
    )


@staff_required
def penduduk_hapus(request, id):
    data = get_object_or_404(Penduduk, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_statistik_list")

    return render(
        request,
        "dashboard/statistik/penduduk/hapus.html",
        {"data": data}
    )


# =====================================================
# DUSUN
# =====================================================
@staff_required
def dusun_tambah(request):
    if request.method == "POST":
        DusunStats.objects.create(
            tahun=request.POST.get("tahun"),
            nama_dusun=request.POST.get("nama_dusun"),
            jumlah=request.POST.get("jumlah"),
        )
        return redirect("dashboard_statistik_list")

    return render(request, "dashboard/statistik/dusun/tambah.html")


@staff_required
def dusun_edit(request, id):
    data = get_object_or_404(DusunStats, id=id)

    if request.method == "POST":
        data.tahun = request.POST.get("tahun")
        data.nama_dusun = request.POST.get("nama_dusun")
        data.jumlah = request.POST.get("jumlah")
        data.save()
        return redirect("dashboard_statistik_list")

    return render(
        request,
        "dashboard/statistik/dusun/edit.html",
        {"data": data}
    )


@staff_required
def dusun_hapus(request, id):
    data = get_object_or_404(DusunStats, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_statistik_list")

    return render(
        request,
        "dashboard/statistik/dusun/hapus.html",
        {"data": data}
    )


# =====================================================
# PEKERJAAN
# =====================================================
@staff_required
def pekerjaan_tambah(request):
    if request.method == "POST":
        PekerjaanStats.objects.create(
            tahun=request.POST.get("tahun"),
            jenis_pekerjaan=request.POST.get("jenis_pekerjaan"),
            jumlah=request.POST.get("jumlah"),
        )
        return redirect("dashboard_statistik_list")

    return render(request, "dashboard/statistik/pekerjaan/tambah.html")


@staff_required
def pekerjaan_edit(request, id):
    data = get_object_or_404(PekerjaanStats, id=id)

    if request.method == "POST":
        data.tahun = request.POST.get("tahun")
        data.jenis_pekerjaan = request.POST.get("jenis_pekerjaan")
        data.jumlah = request.POST.get("jumlah")
        data.save()
        return redirect("dashboard_statistik_list")

    return render(
        request,
        "dashboard/statistik/pekerjaan/edit.html",
        {"data": data}
    )

@staff_required
def pekerjaan_hapus(request, id):
    data = get_object_or_404(PekerjaanStats, id=id)

    if request.method == "POST":
        data.delete()
        return redirect("dashboard_statistik_list")

    return render(
        request,
        "dashboard/statistik/pekerjaan/hapus.html",
        {"data": data}
    )
