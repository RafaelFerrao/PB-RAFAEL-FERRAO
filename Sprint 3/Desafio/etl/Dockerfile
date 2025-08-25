FROM python:3.11-slim

WORKDIR /etl

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "etl.py"]
