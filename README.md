\# Event-Driven User Activity Processor



\## Overview



This project is a Python-based event-driven microservice that processes user activity events using RabbitMQ and PostgreSQL. User activity events are published to a RabbitMQ queue, consumed asynchronously by a Python consumer service, and stored as aggregated user profiles in PostgreSQL.



The project demonstrates core event-driven architecture concepts including message queues, asynchronous processing, dead letter queues (DLQ), idempotent event processing, Docker containerization, and automated testing.



\---



\## Architecture



```text

+------------+

| Producer   |

+------------+

&#x20;      |

&#x20;      v

+----------------------+

| RabbitMQ Queue       |

| user\_activity\_queue  |

+----------------------+

&#x20;      |

&#x20;      v

+----------------------+

| Consumer Service     |

+----------------------+

&#x20;      |

&#x20;      v

+----------------------+

| PostgreSQL Database  |

+----------------------+



Failed Messages

&#x20;      |

&#x20;      v

+----------------------+

| Dead Letter Queue    |

| user\_activity\_dlq    |

+----------------------+

```



\---



\## Technologies Used



\* Python 3.10

\* RabbitMQ

\* PostgreSQL

\* SQLAlchemy

\* Pika

\* FastAPI

\* Docker

\* Docker Compose

\* Pytest



\---



\## Features



\* Event-driven architecture

\* RabbitMQ message queue integration

\* PostgreSQL user profile storage

\* Dead Letter Queue (DLQ) support

\* Idempotent event processing

\* Dockerized deployment

\* Automated testing using Pytest

\* Environment variable configuration

\* Health endpoint implementation



\---



\## Event Schema



Each event follows the structure below:



```json

{

&#x20; "event\_id": "UUID",

&#x20; "user\_id": "UUID",

&#x20; "event\_type": "view",

&#x20; "timestamp": "2026-06-25T12:00:00",

&#x20; "payload": {

&#x20;   "page": "/home"

&#x20; }

}

```



Supported event types:



\* view

\* click

\* purchase



\---



\## Database Schema



\### user\_profiles



| Column           | Type               |

| ---------------- | ------------------ |

| user\_id          | UUID (Primary Key) |

| last\_activity\_at | TIMESTAMP          |

| total\_events     | INTEGER            |

| last\_event\_type  | TEXT               |

| event\_counts     | JSONB              |



\### processed\_events



Used for idempotency.



| Column       | Type               |

| ------------ | ------------------ |

| event\_id     | UUID (Primary Key) |

| processed\_at | TIMESTAMP          |



\---



\## Project Structure



```text

event-driven-service/

│

├── app/

│   ├── consumer.py

│   ├── db.py

│   └── main.py

│

├── tests/

│   └── test\_basic.py

│

├── producer.py

├── bad\_producer.py

├── Dockerfile

├── docker-compose.yml

├── init.sql

├── requirements.txt

├── .env

├── .env.example

└── README.md

```



\---



\## Setup Instructions



\### Clone Repository



```bash

git clone <repository-url>

cd event-driven-service

```



\### Start Services



```bash

docker-compose up --build -d

```



This starts:



\* RabbitMQ

\* PostgreSQL

\* Consumer Service



\---



\## RabbitMQ Management UI



Open:



```text

http://localhost:15672

```



Credentials:



```text

Username: guest

Password: guest

```



\---



\## Generate Events



Run:



```bash

python producer.py

```



The producer generates:



\* 3 unique users

\* 5 events per user

\* Multiple event types



Total events generated:



```text

15 events

```



\---



\## Verify Database Updates



Find PostgreSQL container:



```bash

docker ps

```



Connect:



```bash

docker exec -it <postgres\_container\_id> psql -U postgres -d user\_db

```



Query:



```sql

SELECT \* FROM user\_profiles;

```



Expected:



```text

3 rows

```



Each user should have:



```text

total\_events = 5

```



Example:



```json

{

&#x20; "view": 2,

&#x20; "click": 2,

&#x20; "purchase": 1

}

```



\---



\## Dead Letter Queue (DLQ)



Send an invalid event:



```bash

python bad\_producer.py

```



Open RabbitMQ UI and navigate to:



```text

Queues → user\_activity\_dlq

```



Expected:



```text

Ready = 1

```



This confirms failed messages are routed to the Dead Letter Queue.



\---



\## Running Tests



Install pytest if needed:



```bash

pip install pytest

```



Run tests:



```bash

python -m pytest

```



Expected:



```text

1 passed

```



\---



\## Idempotency



To prevent duplicate event processing:



\* Every processed event is stored in the `processed\_events` table.

\* Duplicate `event\_id` values are ignored.

\* User profile aggregates are updated only once per unique event.



This ensures data consistency even when RabbitMQ re-delivers messages.



\---



\## Health Endpoint



Health endpoint implementation is available in:



```text

app/main.py

```



Endpoint:



```text

GET /health

```



Returns:



```json

{

&#x20; "status": "healthy"

}

```



\---



\## Environment Variables



Example configuration:



```env

POSTGRES\_DB=user\_db

POSTGRES\_USER=postgres

POSTGRES\_PASSWORD=postgres



RABBITMQ\_HOST=rabbitmq



DB\_HOST=postgres

DB\_PORT=5432

```



\---



\## Key Learning Outcomes



\* Event-driven architecture

\* RabbitMQ messaging patterns

\* Dead Letter Queue implementation

\* PostgreSQL integration

\* Idempotent message processing

\* Docker containerization

\* Automated testing

\* Microservice design principles



\---



\## Author



Neeraja Palla



