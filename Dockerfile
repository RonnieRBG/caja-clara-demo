FROM node:22-slim AS frontend
WORKDIR /ui
COPY ux/prototype/cajaclara-ui/package*.json ./
RUN npm ci
COPY ux/prototype/cajaclara-ui/ ./
ENV VITE_API_BASE_URL=/api VITE_USE_MOCKS=false VITE_PUBLIC_DEMO=true
RUN npm run build

FROM python:3.13-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 DJANGO_SETTINGS_MODULE=cajaclara.settings_demo
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
COPY --from=frontend /ui/dist ux/prototype/cajaclara-ui/dist
RUN export DJANGO_SECRET_KEY=solo-para-construir \
 && python manage.py collectstatic --no-input \
 && python manage.py migrate --no-input \
 && python manage.py preparar_demo \
 && useradd --no-create-home app && chown app /app /app/demo.sqlite3
ENV HOME=/tmp
USER app
EXPOSE 8000
CMD ["./iniciar-demo.sh"]
