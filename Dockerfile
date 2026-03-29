FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app.py .

ENV COMMIT_HASH=initial

CMD ["python", "app.py"]
