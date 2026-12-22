"""
Crea la base SQLite de la demo a partir de los CSV del proyecto.

Usa solo 2017-2019, el tramo con actividad pareja: desde 2021 el set casi no tiene ventas.
Los pagos posteriores al corte se dejan como pendientes, porque a esa fecha aún no ocurrían.
"""

import csv
import tempfile
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import BaseCommand

from demo.fechas import poner_al_dia

DESDE, HASTA = "2017-01-01", "2019-12-20"


def leer(nombre):
    with open(Path(settings.BASE_DIR) / "data" / f"{nombre}.csv", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def escribir(carpeta, nombre, filas):
    with open(Path(carpeta) / f"{nombre}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)


class Command(BaseCommand):
    help = "Crea la base de la demo (datos recortados + usuario demo)."

    def handle(self, *args, **options):
        ventas = sorted((v for v in leer("venta") if DESDE <= v["fecha"] <= HASTA), key=lambda v: v["fecha"])
        # El número original lleva la fecha incrustada y no calzaría con la fecha desplazada.
        numeros = {}
        for i, venta in enumerate(ventas, start=1):
            nuevo = f"INV{i:06d}-{venta['id_factura'].rsplit('-', 1)[-1]}"
            numeros[venta["id_factura"]] = nuevo
            venta["id_factura"] = nuevo

        def de_estas_ventas(nombre):
            return [{**f, "id_factura": numeros[f["id_factura"]]} for f in leer(nombre) if f["id_factura"] in numeros]

        cuentas = de_estas_ventas("cuenta_por_cobrar")
        for c in cuentas:
            if c["fecha_pago"] > HASTA:
                c["estado"], c["fecha_pago"] = "PENDIENTE", ""

        with tempfile.TemporaryDirectory() as carpeta:
            escribir(carpeta, "cliente", leer("cliente"))
            escribir(carpeta, "producto", leer("producto"))
            escribir(carpeta, "venta", ventas)
            escribir(carpeta, "detalle_venta", de_estas_ventas("detalle_venta"))
            escribir(carpeta, "cuenta_por_cobrar", cuentas)
            escribir(carpeta, "gastos_insumo", [g for g in leer("gastos_insumo") if DESDE <= g["fecha"] <= HASTA])
            call_command("importar_csv", carpeta=carpeta, fechas_originales=True, stdout=self.stdout)

        poner_al_dia()
        get_user_model().objects.create_user(
            settings.DEMO_USUARIO, password=settings.DEMO_CLAVE, first_name="Usuario", last_name="Demo"
        )
        self.stdout.write(self.style.SUCCESS("Demo lista."))
