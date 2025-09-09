FROM python:3.12-slim
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends curl \
 && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip && pip install uv

COPY pyproject.toml uv.lock ./
RUN uv sync

COPY . .

ENV DJANGO_SETTINGS_MODULE=rate_limiter.settings

RUN uv run manage.py collectstatic --noinput

RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

CMD ["uv", "run", "gunicorn", "-c", "gunicorn.conf.py", "rate_limiter.wsgi:application"]