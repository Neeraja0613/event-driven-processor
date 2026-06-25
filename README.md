# Event-Driven User Activity Processor

## Overview

This project is a Python-based event-driven microservice that processes user activity events using RabbitMQ and PostgreSQL.

User activity events are published to a RabbitMQ queue, consumed asynchronously by a Python consumer service, and aggregated into user profiles stored in PostgreSQL.

The project demonstrates key event-driven architecture concepts, including:

* Message queues
* Asynchronous processing
* Dead Letter Queues (DLQ)
* Idempotent event handling
* Docker containerization
* Automated testing

---

## Architecture

```text
+------------+
| Producer   |
+------------+
       |
       v
+----------------------+
| RabbitMQ Queue       |
| user_activity_queue  |
+----------------------+
       |
       v
+----------------------+
| Consumer Service     |
+----------------------+
       |
       v
+----------------------+
| PostgreSQL Database  |
+----------------------+

Failed Messages
       |
       v
+----------------------+
| Dead Letter Queue    |
| user_activity_dlq    |
+----------------------+
```

---

## Technologies Used

* Python 3.10
* RabbitMQ
* PostgreSQL
* SQLAlchemy
* Pika
* FastAPI
* Docker
* Docker Compose
* Pytest

---

## Features

* Event-driven architecture
* RabbitMQ message queue integration
* PostgreSQL user profile aggregation
* Dead Letter Queue (DLQ) support
* Idempotent event processing
* Dockerized deployment
* Automated testing with Pytest
* Environment-based configuration
* Health check endpoint

---

## Event Schema

Each event follows the structure below:

```json
{
  "event_id": "UUID",
  "user_id": "UUID",
  "event_type": "view",
  "timestamp": "2026-06-25T12:00:00",
  "payload": {
    "page": "/home"
  }
}
```

### Supported Event Types

* `view`
* `click`
* `purchase`

---

## Database Schema

### user_profiles

| Column           | Type               |
| ---------------- | ------------------ |
| user_id          | UUID (Primary Key) |
| last_activity_at | TIMESTAMP          |
| total_events     | INTEGER            |
| last_event_type  | TEXT               |
| event_counts     | JSONB              |

### processed_events

Used to ensure idempotent event processing.

| Column       | Type               |
| ------------ | ------------------ |
| event_id     | UUID (Primary Key) |
| processed_at | TIMESTAMP          |

---

## Project Structure

```text
event-driven-service/
│
├── app/
│   ├── consumer.py
│   ├── db.py
│   └── main.py
│
├── tests/
│   └── test_basic.py
│
├── producer.py
├── bad_producer.py
├── Dockerfile
├── docker-compose.yml
├── init.sql
├── requirements.txt
├── .env
├── .env.example
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd event-driven-service
```

### 2. Start the Services

```bash
docker-compose up --build -d
```

This command starts:

* RabbitMQ
* PostgreSQL
* Consumer Service

---

## RabbitMQ Management UI

Access the RabbitMQ dashboard at:

```text
http://localhost:15672
```

### Default Credentials

```text
Username: guest
Password: guest
```

---

## Generate Sample Events

Run:

```bash
python producer.py
```

The producer generates:

* 3 unique users
* 5 events per user
* Multiple event types

### Total Events Generated

```text
15 events
```

---

## Verify Database Updates

### Find the PostgreSQL Container

```bash
docker ps
```

### Connect to PostgreSQL

```bash
docker exec -it <postgres_container_id> psql -U postgres -d user_db
```

### Query User Profiles

```sql
SELECT * FROM user_profiles;
```

### Expected Result

```text
3 rows
```

Each user profile should contain:

```text
total_events = 5
```

Example `event_counts`:

```json
{
  "view": 2,
  "click": 2,
  "purchase": 1
}
```

---

## Dead Letter Queue (DLQ)

Send an invalid event:

```bash
python bad_producer.py
```

Open the RabbitMQ Management UI and navigate to:

```text
Queues → user_activity_dlq
```

### Expected Result

```text
Ready = 1
```

This confirms that failed messages are correctly routed to the Dead Letter Queue.

---

## Running Tests

Install Pytest if needed:

```bash
pip install pytest
```

Run the test suite:

```bash
python -m pytest
```

### Expected Output

```text
1 passed
```

---

## Idempotency

To prevent duplicate event processing:

1. Every successfully processed event is recorded in the `processed_events` table.
2. Duplicate `event_id` values are ignored.
3. User profile aggregates are updated only once per unique event.

This guarantees data consistency even if RabbitMQ redelivers messages.

---

## Health Endpoint

The health check endpoint is implemented in:

```text
app/main.py
```

### Endpoint

```http
GET /health
```

### Response

```json
{
  "status": "healthy"
}
```

---

## Environment Variables

Example configuration:

```env
POSTGRES_DB=user_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres

RABBITMQ_HOST=rabbitmq

DB_HOST=postgres
DB_PORT=5432
```

---

## Key Learning Outcomes

Through this project, you will gain hands-on experience with:

* Event-driven architecture
* RabbitMQ messaging patterns
* Dead Letter Queue (DLQ) implementation
* PostgreSQL integration
* Idempotent message processing
* Docker containerization
* Automated testing with Pytest
* Microservice design principles

---

## Future Enhancements

* Event retry mechanism with exponential backoff
* Prometheus and Grafana monitoring
* Kubernetes deployment support
* Event schema validation using Pydantic
* Structured logging and distributed tracing
* CI/CD pipeline integration

---

## Author

**Neeraja Palla**
