FROM python:3.13-slim
WORKDIR /app

RUN useradd --create-home app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
USER app
CMD ["python", "app.py"]