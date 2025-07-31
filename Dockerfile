FROM python:3.11-slim
RUN apt-get update
RUN apt-get install -y python3-pip
WORKDIR /keyApp
COPY . .
COPY requirements.txt .
COPY keyapp_service.py .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "keyapp_service.py"]
