FROM python:3.12-slim

WORKDIR /app
RUN adduser --disabled-password --gecos "" appuser

COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/
USER appuser

EXPOSE 5000
CMD ["python", "app/main.py"]
