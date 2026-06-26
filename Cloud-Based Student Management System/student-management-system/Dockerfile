FROM python:3.12

WORKDIR /app

COPY . /app

RUN pip install flask

WORKDIR /app/backend

EXPOSE 5000

CMD ["python", "app.py"]