FROM python:3.11-alpine

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

CMD ["uvicorn", "main:app", "--port", "9092", "--host", "0.0.0.0"]

EXPOSE 9092
