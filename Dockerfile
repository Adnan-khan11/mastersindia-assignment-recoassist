FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app
COPY . /app

# Render web services use PORT=10000 by default. The application reads PORT at runtime.
EXPOSE 10000
CMD ["python", "server.py"]
