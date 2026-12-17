FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY train.py prep_data.py evaluate.py .env.example ./
CMD ["python", "train.py"]
