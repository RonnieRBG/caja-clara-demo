from django.conf import settings
from django.http import FileResponse, JsonResponse
from django.urls import include, path, re_path


def salud(_request):
    return JsonResponse({"estado": "ok"})


def frontend(_request):
    """Las rutas de Vue (/operaciones, /cobros…) devuelven index.html y las resuelve el navegador."""
    respuesta = FileResponse(open(settings.FRONTEND_DIST / "index.html", "rb"), content_type="text/html")
    respuesta["Cache-Control"] = "no-cache"
    return respuesta


urlpatterns = [
    path("salud/", salud),
    path("", include("cajaclara.urls")),
    re_path(r"^(?!api/|admin/|static/|assets/).*$", frontend),
]
