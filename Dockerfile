FROM python:3.10-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# Копируем зависимости отдельно для кеширования слоёв
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Копируем остальной код
COPY . .

# Render ожидает PORT=10000 по умолчанию, но лучше читать из переменной окружения
EXPOSE 10000

# Запускаем через gunicorn, привязываясь к $PORT
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-10000} --workers 1 main:app"]