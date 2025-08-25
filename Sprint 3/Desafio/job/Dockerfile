FROM python:3.11-slim

WORKDIR /job

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "job.py"]
