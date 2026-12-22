from django.core.management.base import BaseCommand

from demo.fechas import poner_al_dia


class Command(BaseCommand):
    help = "Mueve las fechas de la demo a la semana actual (se corre al iniciar el servidor)."

    def handle(self, *args, **options):
        self.stdout.write(f"Fechas desplazadas {poner_al_dia()} días.")
