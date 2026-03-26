# Codemonk Backend Assignment

## Tech Stack
- Django + DRF
- PostgreSQL
- Celery + Redis
- Docker

## Setup

### Run using Docker
docker-compose up --build

---

## APIs

### Register
POST /api/users/register/

### Login
POST /api/users/login/

### Add Paragraph
POST /api/paragraphs/add/

### Search Word
GET /api/paragraphs/search/?word=python

---

## Features
- User authentication using JWT
- Paragraph processing in background (Celery)
- Word frequency search
- Top 10 paragraph results