
FROM python:3.11-alpine AS builder
WORKDIR /app
COPY . .
RUN pip install fastapi uvicorn redis

FROM python:3.11-alpine
WORKDIR /app
COPY --from=builder /app /app
RUN adduser -D appuser
USER appuser
CMD ["uvicorn","app:app","--host","0.0.0.0","--port","8000"]
