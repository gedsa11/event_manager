FROM python:3.12-slim

# evitar archivos .pyc y forzar logs sin buffer
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# instalar deps del sistema necesarias para psycopg2-binary
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# copiar lista de dependencias
COPY requirements.txt .

# instalar dependencias Python
RUN pip install --no-cache-dir -r requirements.txt

# copiar el proyecto Django
COPY . .

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
