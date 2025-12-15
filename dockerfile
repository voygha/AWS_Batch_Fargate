FROM python:3.12-slim

WORKDIR /app

COPY app.py /app/app.py

# Opcional: si tuvieras deps
# COPY requirements.txt /app/requirements.txt
# RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "app.py"]