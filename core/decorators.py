from django.contrib.auth.decorators import user_passes_test

def staff_required(view_func):
    """
    Hanya user dengan is_staff=True yang boleh akses
    """
    decorator = user_passes_test(
        lambda u: u.is_authenticated and u.is_staff,
        login_url="login"
    )
    return decorator(view_func)
