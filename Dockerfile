FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY . /app

ENV FLASK_HOST=0.0.0.0
ENV FLASK_PORT=5000
EXPOSE 5000

CMD ["python", "app/main.py"]