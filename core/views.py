from django.shortcuts import render, get_object_or_404, redirect
from .models import *

# ================= BERANDA =================
def beranda(request):
    summary = APBDSummary.objects.order_by("-tahun").first()

    context = {
        "profil": ProfilDesa.objects.first(),
        "perangkat": PerangkatDesa.objects.all()[:8],
        "penduduk": Penduduk.objects.order_by("-tahun").first(),
        "berita": Berita.objects.order_by("-tanggal")[:6],
        "galeri": Galeri.objects.order_by("-tanggal")[:6],
        "potensi": Potensi.objects.all()[:6],
        "wisata": Wisata.objects.all()[:6],
        "umkm": UMKM.objects.all()[:6],
        "apbd_summary": summary,
        "tahun_terbaru": summary.tahun if summary else None,
        "apbd_pendapatan": APBDPendapatan.objects.filter(
            tahun=summary.tahun
        )[:5] if summary else [],
        "apbd_belanja": APBDBelanja.objects.filter(
            tahun=summary.tahun
        )[:5] if summary else [],
    }
    return render(request, "core/beranda.html", context)


# ================= PROFIL DESA =================
def profil_desa(request):
    context = {
        "profil": ProfilDesa.objects.first(),
        "visi_misi": VisiMisi.objects.first(),
        "letak": LetakGeografis.objects.first(),
        "struktur_list": StrukturOrganisasi.objects.all(),
        "peta_list": PetaAdministratif.objects.all(),
    }
    return render(request, "core/profil_desa.html", context)


# ================= PERANGKAT =================
def perangkat_list(request):
    return render(request, "core/perangkat_list.html", {
        "perangkat": PerangkatDesa.objects.all()
    })

def perangkat_detail(request, id):
    return render(request, "core/perangkat_detail.html", {
        "perangkat": get_object_or_404(PerangkatDesa, id=id)
    })


# ================= BERITA =================
def berita_list(request):
    q = request.GET.get("q")
    berita = Berita.objects.order_by("-tanggal")
    if q:
        berita = berita.filter(judul__icontains=q)
    return render(request, "core/berita_list.html", {"berita": berita})

def berita_detail(request, id):
    return render(request, "core/berita_detail.html", {
        "berita": get_object_or_404(Berita, id=id)
    })


# ================= GALERI =================
def galeri_list(request):
    return render(request, "core/galeri_list.html", {
        "galeri": Galeri.objects.order_by("-tanggal")
    })

def galeri_detail(request, id):
    return render(request, "core/galeri_detail.html", {
        "galeri": get_object_or_404(Galeri, id=id)
    })


# ================= STATISTIK =================
def statistik(request):
    tahun = request.GET.get("tahun")

    tahun_list = list(
        Penduduk.objects.values_list("tahun", flat=True)
        .distinct()
        .order_by("-tahun")
    )

    obj = (
        Penduduk.objects.filter(tahun=tahun).first()
        if tahun else Penduduk.objects.order_by("-tahun").first()
    )

    penduduk = None
    if obj:
        penduduk = {
            "tahun": obj.tahun,
            "total": obj.total,
            "laki": obj.laki,
            "perempuan": obj.perempuan,
            "kk": obj.kk,
        }

    penduduk_tren = list(
        Penduduk.objects.order_by("tahun")
        .values("tahun", "total")
    )

    context = {
        "penduduk": penduduk,
        "tahun_list": tahun_list,
        "tahun_dipilih": penduduk["tahun"] if penduduk else None,
        "penduduk_tren": penduduk_tren,
    }

    return render(request, "core/statistik.html", context)


# ================= APBD =================
def apbdes(request):
    tahun_dipilih = request.GET.get("tahun")

    tahun_list = (
        APBDSummary.objects
        .values_list("tahun", flat=True)
        .distinct()
        .order_by("-tahun")
    )

    if not tahun_dipilih and tahun_list:
        tahun_dipilih = tahun_list[0]

    summary = APBDSummary.objects.filter(tahun=tahun_dipilih).first()

    pendapatan = list(
        APBDPendapatan.objects
        .filter(tahun=tahun_dipilih)
        .values("sumber", "jumlah")
    )

    belanja = list(
        APBDBelanja.objects
        .filter(tahun=tahun_dipilih)
        .values("bidang", "jumlah")
    )

    context = {
        "tahun_list": tahun_list,
        "tahun_dipilih": int(tahun_dipilih) if tahun_dipilih else None,
        "summary": summary,
        "pendapatan": pendapatan,
        "belanja": belanja,
    }
    return render(request, "core/apbdes_list.html", context)

# ================= POTENSI =================
def potensi_list(request):
    return render(request, "core/potensi_list.html", {
        "potensi": Potensi.objects.all()
    })

def potensi_detail(request, id):
    return render(request, "core/potensi_detail.html", {
        "potensi": get_object_or_404(Potensi, id=id)
    })


# ================= WISATA =================
def wisata_list(request):
    return render(request, "core/wisata_list.html", {
        "wisata": Wisata.objects.all()
    })

def wisata_detail(request, id):
    return render(request, "core/wisata_detail.html", {
        "wisata": get_object_or_404(Wisata, id=id)
    })


# ================= UMKM =================
def umkm_list(request):
    return render(request, "core/umkm_list.html", {
        "umkm": UMKM.objects.all()
    })

def umkm_detail(request, id):
    return render(request, "core/umkm_detail.html", {
        "umkm": get_object_or_404(UMKM, id=id)
    })


# ================= KONTAK + PENGADUAN =================
def kontak(request):
    pengaturan = PengaturanDesa.objects.first()

    if request.method == "POST":
        Pengaduan.objects.create(
            nama=request.POST.get("nama"),
            email=request.POST.get("email"),
            telepon=request.POST.get("telepon"),
            judul=request.POST.get("judul"),
            isi=request.POST.get("isi"),
        )
        return redirect("kontak")

    return render(request, "core/kontak.html", {
        "pengaturan": pengaturan
    })
