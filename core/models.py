from django.db import models

# ================= PROFIL DESA =================
class ProfilDesa(models.Model):
    nama_desa = models.CharField(max_length=100)
    nama_kepala = models.CharField(max_length=100, null=True, blank=True)
    sambutan = models.TextField(null=True, blank=True)
    foto = models.ImageField(upload_to="profil/", null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "profil_desa"

    def __str__(self):
        return self.nama_desa


class PengaturanDesa(models.Model):
    nama_desa = models.CharField(max_length=100)
    deskripsi_singkat = models.TextField(null=True, blank=True)
    alamat_singkat = models.CharField(max_length=255, null=True, blank=True)
    alamat_lengkap = models.CharField(max_length=255, null=True, blank=True)
    telepon = models.CharField(max_length=20, null=True, blank=True)
    email = models.CharField(max_length=100, null=True, blank=True)
    link_facebook = models.CharField(max_length=255, null=True, blank=True)
    link_instagram = models.CharField(max_length=255, null=True, blank=True)
    link_whatsapp = models.CharField(max_length=255, null=True, blank=True)
    embed_peta = models.TextField(null=True, blank=True)
    pembuat = models.CharField(max_length=100, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "pengaturan_desa"

    def __str__(self):
        return self.nama_desa


class LetakGeografis(models.Model):
    deskripsi = models.TextField()
    link_maps = models.CharField(max_length=500, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "letak_geografis"

    def __str__(self):
        return "Letak Geografis"


class StrukturOrganisasi(models.Model):
    judul = models.CharField(max_length=100)
    file_struktur = models.FileField(upload_to="struktur/")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "struktur_organisasi"

    def __str__(self):
        return self.judul


class PetaAdministratif(models.Model):
    judul = models.CharField(max_length=100)
    file_peta = models.FileField(upload_to="peta/")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "peta_administratif"

    def __str__(self):
        return self.judul


class VisiMisi(models.Model):
    visi = models.TextField()
    misi = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "visi_misi"

    def __str__(self):
        return "Visi & Misi Desa"
    
    
# ================= PENGADUAN =================
class Pengaduan(models.Model):
    nama = models.CharField(max_length=100)
    email = models.CharField(max_length=100, null=True, blank=True)
    telepon = models.CharField(max_length=20, null=True, blank=True)
    judul = models.CharField(max_length=150)
    isi = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=[
            ('baru', 'Baru'),
            ('diproses', 'Diproses'),
            ('selesai', 'Selesai')
        ],
        default='baru'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "pengaduan"

    def __str__(self):
        return self.judul
    


# ================= PERANGKAT DESA =================
class PerangkatDesa(models.Model):
    nama = models.CharField(max_length=100)
    jabatan = models.CharField(max_length=100)
    foto = models.ImageField(upload_to="perangkat/", null=True, blank=True)

    class Meta:
        db_table = "perangkat_desa"

    def __str__(self):
        return f"{self.jabatan} - {self.nama}"


# ================= BERITA =================
class Berita(models.Model):
    judul = models.CharField(max_length=255)
    isi = models.TextField()
    gambar = models.ImageField(upload_to="berita/", null=True, blank=True)
    kategori = models.CharField(max_length=100, default="Umum")
    tanggal = models.DateTimeField()
    penulis = models.CharField(max_length=100, default="Admin")

    class Meta:
        db_table = "berita"

    def __str__(self):
        return self.judul


# ================= GALERI =================
class Galeri(models.Model):
    judul = models.CharField(max_length=150)
    keterangan = models.TextField(null=True, blank=True)
    tipe = models.CharField(max_length=10)  # foto / video
    file = models.FileField(upload_to="galeri/", null=True, blank=True)
    link = models.CharField(max_length=255, null=True, blank=True)
    tanggal = models.DateTimeField()

    class Meta:
        db_table = "galeri"

    def __str__(self):
        return self.judul


# ================= PENDUDUK (STATISTIK) =================
class Penduduk(models.Model):
    tahun = models.IntegerField()
    total = models.IntegerField(default=0)
    laki = models.IntegerField(default=0)
    perempuan = models.IntegerField(default=0)
    kk = models.IntegerField(default=0)

    class Meta:
        db_table = "penduduk"

    def __str__(self):
        return f"Penduduk {self.tahun}"


# ================= APBD =================
class APBDPendapatan(models.Model):
    tahun = models.IntegerField()
    sumber = models.CharField(max_length=100)
    jumlah = models.BigIntegerField(default=0)

    class Meta:
        db_table = "apbd_pendapatan"

    def __str__(self):
        return f"{self.sumber} - {self.tahun}"


class APBDBelanja(models.Model):
    tahun = models.IntegerField()
    bidang = models.CharField(max_length=100)
    jumlah = models.BigIntegerField(default=0)
    persentase = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = "apbd_belanja"

    def __str__(self):
        return f"{self.bidang} - {self.tahun}"


class APBDSummary(models.Model):
    tahun = models.IntegerField()
    pendapatan = models.BigIntegerField(default=0)
    belanja = models.BigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "apbd_summary"

    def __str__(self):
        return f"APBD {self.tahun}"


# ================= POTENSI DESA =================
class Potensi(models.Model):
    judul = models.CharField(max_length=255)
    deskripsi = models.TextField(null=True, blank=True)
    gambar = models.ImageField(upload_to='potensi/', null=True, blank=True)

    class Meta:
        db_table = "potensi_desa"

    def __str__(self):
        return self.judul


# ================= WISATA =================
class Wisata(models.Model):
    nama = models.CharField(max_length=100)
    deskripsi = models.TextField(null=True, blank=True)
    gambar = models.ImageField(upload_to="wisata/", null=True, blank=True)
    tanggal = models.DateField(null=True, blank=True)

    class Meta:
        db_table = "wisata"

    def __str__(self):
        return self.nama


# ================= UMKM =================
class UMKM(models.Model):
    nama_produk = models.CharField(max_length=100)
    deskripsi = models.TextField(null=True, blank=True)
    harga = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    nama_penjual = models.CharField(max_length=255, null=True, blank=True)
    kontak_penjual = models.CharField(max_length=20, null=True, blank=True)
    gambar = models.ImageField(upload_to="umkm/", null=True, blank=True)

    class Meta:
        db_table = "umkm"

    def __str__(self):
        return self.nama_produk


# ================= STATISTIK =================

class DusunStats(models.Model):
    tahun = models.IntegerField()
    nama_dusun = models.CharField(max_length=100)
    jumlah = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "dusun_stats"
        unique_together = ("tahun", "nama_dusun")

    def __str__(self):
        return f"{self.nama_dusun} ({self.tahun})"


class PekerjaanStats(models.Model):
    tahun = models.IntegerField()
    jenis_pekerjaan = models.CharField(max_length=100)
    jumlah = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "pekerjaan_stats"
        unique_together = ("tahun", "jenis_pekerjaan")

    def __str__(self):
        return f"{self.jenis_pekerjaan} ({self.tahun})"


class PendidikanStats(models.Model):
    tahun = models.IntegerField()
    jenjang = models.CharField(max_length=100)
    jumlah = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "pendidikan_stats"
        unique_together = ("tahun", "jenjang")

    def __str__(self):
        return f"{self.jenjang} ({self.tahun})"


class PerkawinanStats(models.Model):
    tahun = models.IntegerField()
    status = models.CharField(max_length=50)
    jumlah = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "perkawinan_stats"
        unique_together = ("tahun", "status")

    def __str__(self):
        return f"{self.status} ({self.tahun})"


class UmurStats(models.Model):
    tahun = models.IntegerField()
    kelompok_umur = models.CharField(max_length=20)
    laki = models.PositiveIntegerField(default=0)
    perempuan = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "umur_stats"
        unique_together = ("tahun", "kelompok_umur")

    def __str__(self):
        return f"{self.kelompok_umur} ({self.tahun})"

