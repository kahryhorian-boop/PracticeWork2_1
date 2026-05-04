
# URL Shortener Service (Variant 2)

##  Overview
This project is a containerized URL shortening service built with FastAPI and Redis.


##  Features
- Shorten URLs
- Redirect using short code
- Health check endpoint
- Redis-based storage with TTL

##  Technologies
- Python 3.11
- FastAPI
- Redis 7
- Docker + docker-compose

##  How to run

### Build
```
docker build -t url-shortener .
```

### Run
```
docker compose up
```

### API endpoints
- POST /shorten
- GET /{code}
- GET /health

##  Environment variables
- REDIS_PASSWORD
- TTL

##  Notes
- Uses multi-stage Docker build
- Runs as non-root user
- Designed for small footprint (<300MB target)

##  AI Usage
AI tools were used to:
- Generate Dockerfile
- Create FastAPI endpoints
- Optimize container configuration

##  Conclusion
This project demonstrates practical containerization with Docker and integration of backend service with Redis.
