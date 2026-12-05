FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir flask
COPY sidecar.py .
EXPOSE 8081
CMD ["python", "sidecar.py"]