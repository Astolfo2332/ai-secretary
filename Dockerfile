FROM python:3.12-bullseye
LABEL authors="Miguel López Vélez"

RUN apt update && apt upgrade -y && apt install libreoffice -y && apt clean

WORKDIR /app
COPY ./app /app
COPY pyproject.toml /app/pyproject.toml
COPY main.py /app/main.py

RUN pip install --break-system-packages uv

RUN pip install --no-cache-dir --upgrade pip && \
    uv pip install --no-cache-dir --system -r pyproject.toml

CMD ["uvicorn", "main:app", "--proxy-headers", "--host", "0.0.0.0", "--port", "8080", "--reload"]