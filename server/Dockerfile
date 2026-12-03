FROM node:20-alpine AS frontend-builder
WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm install --no-audit --no-fund
COPY frontend/ ./
RUN CI=false npm run build

FROM python:3.12-slim
ENV PYTHONBUFFERED=1
ENV PYTHONWRITEBYTECODE=1
ENV APP=/app

WORKDIR $APP

COPY requirements.txt $APP
RUN pip3 install --no-cache-dir -r requirements.txt flask nltk && \
    python3 -c "import nltk; nltk.download('vader_lexicon')"

COPY . $APP
COPY --from=frontend-builder /frontend/build $APP/frontend/build

EXPOSE 8000

RUN chmod +x /app/entrypoint.sh
ENTRYPOINT ["/bin/bash", "/app/entrypoint.sh"]
CMD ["gunicorn", "--bind", ":8000", "--workers", "3", "djangoproj.wsgi"]
