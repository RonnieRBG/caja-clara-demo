"""Desplazamiento de fechas de la demo: la última venta queda siempre en los últimos 7 días."""

from datetime import timedelta

from django.db import connection, transaction
from django.db.models import Max
from django.utils import timezone

from finanzas.models import Venta

COLUMNAS = {
    "venta": ["fecha"],
    "gastos_insumo": ["fecha"],
    "cuenta_por_cobrar": ["fecha_vencimiento", "fecha_pago"],
}


def poner_al_dia():
    """Suma semanas completas, para conservar el día de la semana. Devuelve los días movidos."""
    ultima = Venta.objects.aggregate(m=Max("fecha"))["m"]
    if ultima is None:
        return 0
    semanas = (timezone.localdate() - timedelta(days=1) - ultima).days // 7
    if semanas <= 0:
        return 0
    dias = semanas * 7
    with transaction.atomic(), connection.cursor() as cursor:
        for tabla, columnas in COLUMNAS.items():
            cambios = ", ".join(f"{c} = date({c}, '+{dias} days')" for c in columnas)
            cursor.execute(f"UPDATE {tabla} SET {cambios}")
    return dias
