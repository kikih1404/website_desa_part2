from .models import PengaturanDesa

def pengaturan_desa(request):
    return {
        "pengaturan": PengaturanDesa.objects.order_by("-updated_at").first()
    }
