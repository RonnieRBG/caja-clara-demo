"""Configuración de la demo pública: un solo servicio, SQLite propia y frontend incluido."""

import os

# La demo nunca usa una base externa, aunque existan variables DB_* en el entorno.
os.environ["DB_ENGINE"] = ""
os.environ.setdefault("DJANGO_DEBUG", "False")

from .settings import *  # noqa: E402,F401,F403
from .settings import BASE_DIR, INSTALLED_APPS  # noqa: E402

INSTALLED_APPS = [*INSTALLED_APPS, "demo"]
ROOT_URLCONF = "demo.urls"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "demo.sqlite3",
        "OPTIONS": {"timeout": 20, "transaction_mode": "IMMEDIATE"},
    }
}

FRONTEND_DIST = BASE_DIR / "ux" / "prototype" / "cajaclara-ui" / "dist"
WHITENOISE_ROOT = FRONTEND_DIST

# Credenciales públicas a propósito: solo dan acceso a datos de ejemplo que se reinician.
DEMO_USUARIO = "demo"
DEMO_CLAVE = "demo-cajaclara"
SECURE_REDIRECT_EXEMPT = [r"^salud/"]
