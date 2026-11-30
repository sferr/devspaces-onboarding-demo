FROM registry.access.redhat.com/ubi9/python-312:latest

WORKDIR /app
COPY app.py /app/app.py

ENV PORT=8080
EXPOSE 8080

CMD ["python3", "/app/app.py"]
