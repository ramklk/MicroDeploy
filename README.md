# MicroDeploy

A DevOps Microservices Project using:

- FastAPI
- Docker
- Nginx
- GitHub Actions
- Linux Shell Scripts

---

## Architecture

                +-------------+
                |   NGINX     |
                +------+------+ 
                       |
        +--------------+--------------+
        |                             |
        v                             v

+---------------+         +----------------+
| Auth Service  |         | Data Service   |
| /login        |         | /users         |
+---------------+         +----------------+

               ^
               |
               |
      +--------+--------+
      |   API Gateway   |
      +-----------------+

---

## Run Project

docker compose build

docker compose up -d

---

## Test Endpoints

POST

http://localhost/auth

GET

http://localhost/data

---

## CI/CD Pipeline

1. Push code to GitHub
2. GitHub Actions triggers
3. Run unit tests
4. Build Docker images
5. Deploy containers

---

## Health Check

bash scripts/health_check.sh

---

## Monitoring

python scripts/monitor.py

---

## Rollback

bash scripts/rollback.sh