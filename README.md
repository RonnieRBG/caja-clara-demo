# Caja Clara (demo de portfolio)

Sistema de flujo de caja para pymes: cuánta plata entra, cuánta sale y cuánto deben los clientes.

## Ver la demo

**👉 https://caja-clara-demo.onrender.com**

1. Abre el link. La primera carga puede tardar cerca de un minuto, porque el servidor gratuito se duerme cuando no se usa.
2. Presiona **Entrar a la demo**. No hace falta registrarse.

Para probar la API directamente: usuario `demo`, clave `demo-cajaclara`, en `POST /api/auth/login/`. Son credenciales públicas y solo dan acceso a datos de ejemplo.

![Panel principal](docs/dashboard.png)

Proyecto grupal del Bootcamp Talento Digital. Esta es una copia independiente, preparada para funcionar como demo pública. El repositorio del equipo, con el historial y la autoría de cada parte, es [RonnieRBG/td_cajaclara](https://github.com/RonnieRBG/td_cajaclara).

## Qué se puede hacer en la demo

- Ver el flujo de caja del mes, por semana y por canal de venta.
- Registrar ventas, gastos y pagos de clientes.
- Revisar deudas vencidas o por vencer, con un recordatorio sugerido.
- Comparar meses y exportar el resumen a Excel.

Los datos son de ejemplo y vuelven a su estado inicial cada vez que el servidor se reinicia.

## Tecnologías

- **Backend:** Python, Django, Django REST Framework, JWT
- **Frontend:** Vue 3, Vite
- **Datos:** SQLite en la demo; PostgreSQL (Neon) en el proyecto del equipo
- **Publicación:** Docker en Render

## Cómo está armada la demo

Un solo contenedor sirve la API y el frontend. Al construirlo se crea una base SQLite con unas 38 mil ventas de los CSV del proyecto. Al iniciar, las fechas se mueven por semanas completas para que siempre haya actividad reciente.

| Archivo | Función |
| :-- | :-- |
| `demo/` | Carga de datos, ajuste de fechas y rutas del frontend |
| `cajaclara/settings_demo.py` | Configuración de la demo, aislada de la base del equipo |
| `Dockerfile`, `render.yaml` | Construcción y publicación |

## Correrla en local

```bash
docker build -t caja-clara-demo .
docker run -p 8000:8000 -e DJANGO_SECRET_KEY=una-clave-larga -e DJANGO_SSL_REDIRECT=False caja-clara-demo
```

Abre http://localhost:8000.

## Documentación

- [API](API_DOCUMENTACION.md)
- [README original del equipo](docs/equipo/README-original.md)
