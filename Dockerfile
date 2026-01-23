# Базовый образ Python
FROM python:3.11-slim

# Переменные окружения
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DEBUG=True

# Рабочая директория
WORKDIR /app

# Устанавливаем системные зависимости для Pillow и PostgreSQL
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libjpeg-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# Копируем и устанавливаем Python зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . .

# Создаем необходимые директории
RUN mkdir -p static media staticfiles

# Применяем миграции и собираем статику
RUN python manage.py migrate --noinput && \
    python manage.py collectstatic --noinput

# Открываем порт
EXPOSE 8000

# Команда запуска
# Для локального использования: python manage.py runserver
# Для продакшена: gunicorn (устанавливается через requirements.txt)
CMD ["sh", "-c", "python manage.py migrate && gunicorn shop_proj.wsgi:application --bind 0.0.0.0:8000 --workers 2"]

