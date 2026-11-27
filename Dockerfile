# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
FROM python:3.12-slim

LABEL authors="toni"

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

ENTRYPOINT ["python", "main.py"]