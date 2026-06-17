# 🚀 FastAPI Redis Employee Cache API

A production-ready Employee Management REST API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, **Redis**, and **Docker**.

This project demonstrates how to implement **Redis caching** to improve API performance by reducing database queries.

---

## 📌 Features

- ✅ Employee CRUD APIs
- ✅ PostgreSQL Database
- ✅ SQLAlchemy ORM
- ✅ Redis Cache
- ✅ Cache Expiration (TTL)
- ✅ Automatic Cache Invalidation
- ✅ Docker Support
- ✅ Environment Variables (.env)
- ✅ Interactive Swagger Documentation

---

# 🛠 Tech Stack

- Python 3.11+
- FastAPI
- PostgreSQL
- SQLAlchemy
- Redis
- Docker
- Pydantic
- Uvicorn

---

# 📂 Project Structure

```text
fastapi-redis-employee-cache/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── redis_client.py
│   ├── models.py
│   ├── schemas.py
│   └── employee_service.py
│
├── .env
├── .gitignore
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

# 🏗 System Architecture

```text
                Client
                   │
                   ▼
            FastAPI REST API
                   │
        ┌──────────┴──────────┐
        ▼                     ▼
     Redis Cache         PostgreSQL
        │                     │
        └──────────┬──────────┘
                   ▼
              API Response
```

---

# 🔄 Cache Flow

### First Request

```text
Client

↓

GET /employees/1

↓

Redis

↓

Cache Miss

↓

PostgreSQL

↓

Store Data in Redis

↓

Return Response
```

---

### Second Request

```text
Client

↓

GET /employees/1

↓

Redis

↓

Cache Hit

↓

Return Response
```

---

### Update Employee

```text
PUT /employees/1

↓

Update PostgreSQL

↓

Delete Redis Cache

↓

Next Request

↓

Fetch Latest Data

↓

Store in Redis Again
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/fastapi-redis-employee-cache.git

cd fastapi-redis-employee-cache
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🚀 Start PostgreSQL & Redis

```bash
docker-compose up -d
```

Verify containers

```bash
docker ps
```

Expected

```
employee-postgres

employee-redis
```

---

# 🔐 Environment Variables

Create a `.env` file

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/employee_db

REDIS_HOST=localhost
REDIS_PORT=6379

CACHE_EXPIRE_SECONDS=300
```

---

# ▶️ Run Application

```bash
uvicorn app.main:app --reload
```

Application URL

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# 📌 API Endpoints

## Create Employee

**POST**

```
/employees
```

Request

```json
{
  "name": "Idur Basha",
  "email": "idurbasha@example.com",
  "department": "IT",
  "salary": 60000
}
```

---

## Get All Employees

**GET**

```
/employees
```

---

## Get Employee By ID

**GET**

```
/employees/1
```

### First Response

```json
{
  "source": "database",
  "data": {
    "id": 1,
    "name": "Idur Basha",
    "email": "idurbasha@example.com",
    "department": "IT",
    "salary": 60000
  }
}
```

### Second Response

```json
{
  "source": "redis_cache",
  "data": {
    "id": 1,
    "name": "Idur Basha",
    "email": "idurbasha@example.com",
    "department": "IT",
    "salary": 60000
  }
}
```

---

## Update Employee

**PUT**

```
/employees/1
```

---

## Delete Employee

**DELETE**

```
/employees/1
```

---

# ⚡ Redis Caching

Redis is used to cache employee details.

Example Redis Key

```
employee:1
```

Cache TTL

```
300 Seconds
```

---

# 📊 Project Workflow

```text
Create Employee
        │
        ▼
 PostgreSQL
        │
        ▼
 GET Employee
        │
        ▼
 Redis Cache
        │
 ┌──────┴───────┐
 │              │
Cache Hit   Cache Miss
 │              │
 ▼              ▼
Response   PostgreSQL
                 │
                 ▼
          Store in Redis
                 │
                 ▼
             Response
```

---

# 📈 Future Improvements

- JWT Authentication
- Role-Based Access Control (RBAC)
- Pagination
- Search & Filtering
- Background Tasks
- Redis Pub/Sub
- Redis Streams
- Docker Compose with Nginx
- Unit Testing
- CI/CD Pipeline (GitHub Actions)
- Kubernetes Deployment
- Prometheus Monitoring
- Grafana Dashboard

---

# 🎯 Learning Objectives

This project demonstrates:

- FastAPI REST API Development
- PostgreSQL Integration
- SQLAlchemy ORM
- Redis Caching
- Cache Invalidation
- Cache Expiration (TTL)
- Docker Basics
- Environment Variable Management
- CRUD API Design
- API Performance Optimization

---

# ⭐ Why Redis?

Without Redis

```
API

↓

PostgreSQL

↓

Response
```

Every request hits the database.

With Redis

```
API

↓

Redis

↓

Cache Hit

↓

Response
```

This significantly reduces database load and improves API response time.

---

# 📄 License

This project is open-source and intended for learning and portfolio purposes.

---

# 👨‍💻 Author

**Idurbasha Shaik**

**Python Backend Developer | FastAPI | PostgreSQL | Redis | Docker**

If you found this project helpful, please ⭐ star the repository.