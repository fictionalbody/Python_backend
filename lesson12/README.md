## Overview
This project demonstrates how to deploy a Django application in a production environment using Gunicorn as the application server and Nginx as a reverse proxy. The setup also includes static file serving and optional containerization with Docker and Docker Compose.

## Configuration Rationale

- **Gunicorn** is used as the WSGI application server to efficiently handle multiple requests and provide better performance and reliability than Django's built-in development server.
- **Nginx** acts as a reverse proxy, forwarding client requests to Gunicorn, serving static files directly, and providing additional security, buffering, and load balancing.
- **Static files** are served by Nginx to reduce the load on the application server and improve response times.
- **Configuration files** (`gunicorn.conf.py`, `nginx/demo.conf`) are provided to ensure best practices for production, including worker management, timeouts, and proper proxy headers.
- **Docker & Docker Compose**: Containerization ensures consistent environments across development, staging, and production, and makes orchestration of multiple services easy.

## Deployment Instructions

### 1. Install Dependencies


Install Python dependencies (using [uv](https://github.com/astral-sh/uv)):

```bash
uv install
```

Install Nginx (on Ubuntu):

```bash
sudo apt install nginx
```

### 2. Collect Static Files

Set `STATIC_ROOT` in your Django settings and run:

```bash
uv run manage.py collectstatic
```

### 3. Run Gunicorn

Start Gunicorn with the provided config:

```bash
uv run gunicorn -c gunicorn.conf.py rate_limiter.wsgi:application
```

### 4. Configure and Start Nginx

Copy `nginx/demo.conf` to your Nginx config directory or run Nginx with the custom config:

```bash
sudo nginx -c $(pwd)/nginx/demo.conf
```

Check Nginx status:

```bash
sudo systemctl status nginx
```

### 5. Access the Application

Visit your server's IP or domain in a browser. Nginx will proxy requests to Gunicorn and serve static files directly.

### 6. Docker & Docker Compose

Build and run the containers:

```bash
docker-compose up --build
```

This will start Django (with Gunicorn) and Nginx in separate containers, orchestrated by Docker Compose.

## File Structure

- `gunicorn.conf.py` – Gunicorn production configuration
- `nginx/demo.conf` – Nginx reverse proxy and static file config
- `Dockerfile` – Containerizes the Django app
- `docker-compose.yml` – Orchestrates Django, Gunicorn, and Nginx
- `staticfiles/` – Collected static files for Nginx
