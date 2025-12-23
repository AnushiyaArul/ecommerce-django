from django.http import HttpResponseForbidden

def role_required(allowed_roles=[]):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return HttpResponseForbidden("Login required")

            if request.user.profile.role not in allowed_roles:
                return HttpResponseForbidden("Access Denied")

            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
