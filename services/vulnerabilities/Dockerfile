FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN useradd --create-home appuser && mkdir /data && chown appuser /data
COPY app.py common.py db.py engineering.py runtime.py manage.py ./
COPY services/ ./services/
USER appuser
ENV SERVICE=vulnerabilities PORT=8000 DATABASE=/data/security.db
EXPOSE 8000
CMD ["python", "runtime.py"]
