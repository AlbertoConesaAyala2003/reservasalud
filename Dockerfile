FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ src/
ENV PYTHONPATH=/app/src
RUN useradd --create-home appuser
USER appuser
EXPOSE 8000
CMD ["uvicorn", "citas_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
