FROM python:3.11-slim

WORKDIR /build

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip && \
pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

RUN adduser --disabled-password --gecos '' appuser && \
chown -R appuser:appuser /build

USER appuser

CMD ["python", "app.py"]
