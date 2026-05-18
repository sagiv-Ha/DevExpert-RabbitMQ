# 🐇 RabbitMQ Producer & Consumer System

![RabbitMQ](https://img.shields.io/badge/RabbitMQ-FF6600?style=for-the-badge&logo=rabbitmq&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![DevOps](https://img.shields.io/badge/DevOps-222222?style=for-the-badge&logo=dev.to&logoColor=white)

---

# 📖 Project Overview

This project demonstrates a complete RabbitMQ messaging system using:

- Python Producer
- RabbitMQ Queue
- Python Consumer
- Docker Compose
- RabbitMQ Management Dashboard
- HTTP API using curl

The system demonstrates asynchronous communication between services using a message broker architecture.

---

# 🏗️ System Architecture

```text
Producer (Python)
        ↓
RabbitMQ Queue
        ↓
Consumer (Python)
```

Additional testing:

```text
curl → RabbitMQ HTTP API → Queue → Consumer
```

---

# 📂 Project Structure

```text
.
│   consumer.py
│   docker-compose.yml
│   producer.py
│   README.md
│   requirements.txt
│
└───screenshots
        consumer-drained-queue.png
        curl-message-consumed.png
        curl-message-waiting.png
        docker-ps.png
        producer-without-consumer.png
        rabbitmq-running.png
```

---

# ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Producer & Consumer services |
| RabbitMQ | Message broker |
| Docker | Container platform |
| Docker Compose | RabbitMQ deployment |
| curl | HTTP API testing |

---

# 🚀 Step 1 — RabbitMQ Setup

## docker-compose.yml

```yaml
version: '3'

services:
  rabbitmq:
    image: rabbitmq:3-management
    container_name: rabbitmq
    ports:
      - "5672:5672"
      - "15672:15672"
```

## Explanation

| Port | Purpose |
|---|---|
| 5672 | RabbitMQ messaging port |
| 15672 | RabbitMQ Web Management Dashboard |

## Start RabbitMQ

```bash
docker compose up -d
```

## Verify Running Container

```bash
docker ps
```

## RabbitMQ Dashboard

```text
http://localhost:15672
```

Credentials:

```text
guest / guest
```

---

# 📸 RabbitMQ Running

## Docker Container Running

![Docker PS](screenshots/docker-ps.png)

## RabbitMQ Dashboard

![RabbitMQ Running](screenshots/rabbitmq-running.png)

---

# 📤 Step 2 — Producer Service

## producer.py

The Producer sends messages into RabbitMQ queue named:

```text
events
```

Each message contains:

- username
- event_type
- timestamp

## Example Message

```json
{
  "username": "user1",
  "event_type": "user_registered",
  "timestamp": "2026-01-01T10:00:00"
}
```

## Producer Logic

- Connect to RabbitMQ
- Create queue if not exists
- Generate 10 messages
- Publish messages into queue

## Run Producer

```bash
py producer.py
```

---

# 📸 Producer Without Consumer

In this test the producer runs while no consumer is connected.

Messages accumulate inside RabbitMQ queue.

## Observation

- Ready messages increase
- Messages remain stored
- No consumer activity

![Producer Without Consumer](screenshots/producer-without-consumer.png)

---

# 📥 Step 3 — Consumer Service

## consumer.py

The Consumer listens to queue:

```text
events
```

It processes incoming messages and prints them in readable format.

## Consumer Logic

- Connect to RabbitMQ
- Listen to queue
- Receive JSON messages
- Process messages
- Print message content

## Run Consumer

```bash
py consumer.py
```

---

# 📸 Consumer Processing Messages

When the consumer starts:

- RabbitMQ delivers queued messages
- Ready messages decrease
- Queue becomes empty

![Consumer Queue Drained](screenshots/consumer-drained-queue.png)

---

# 🌐 Step 4 — Send Messages Using curl

RabbitMQ HTTP API was used to publish messages directly.

## curl Command

```bash
curl -u guest:guest \
-H "content-type:application/json" \
-X POST \
-d '{
  "properties": {},
  "routing_key": "events",
  "payload": "Message sent via curl",
  "payload_encoding": "string"
}' \
http://localhost:15672/api/exchanges/%2F/amq.default/publish
```

---

# 📸 curl Message Waiting in Queue

When no consumer is active:

- Message remains inside queue
- Ready messages increase

![Curl Waiting](screenshots/curl-message-waiting.png)

---

# 📸 curl Message Consumed

When the consumer reconnects:

- RabbitMQ delivers queued messages
- Queue becomes empty again

![Curl Consumed](screenshots/curl-message-consumed.png)

---

# 🔍 RabbitMQ Concepts

## What is a Message Broker?

A message broker is middleware that transfers messages between services.

RabbitMQ stores, routes, and delivers messages between producers and consumers.

---

## Why RabbitMQ is Asynchronous?

Producer and consumer do not communicate directly.

The producer sends messages independently while the consumer processes them later.

---

## Producer vs Consumer

| Producer | Consumer |
|---|---|
| Sends messages | Receives messages |
| Creates events | Processes events |
| Publishes to queue | Consumes from queue |

---

## What Happens if No Consumer Exists?

Messages remain stored inside the queue until a consumer becomes available.

---

## Why Use Queues Instead of Direct API Calls?

Queues provide:

- Reliability
- Scalability
- Decoupling
- Asynchronous processing
- Better fault tolerance

---

# 🔄 RabbitMQ Queue Behavior

## Multiple Consumers

If multiple consumers listen to the same queue:

- RabbitMQ distributes messages between them
- Each message is processed once

---

## Competing Consumers

Consumers compete for messages from the same queue.

RabbitMQ balances workload automatically.

---

## Horizontal Scaling Benefits

Adding more consumers improves:

- Throughput
- Performance
- Load distribution
- Parallel processing

---

# 📊 Ready vs Unacked Messages

| Status | Meaning |
|---|---|
| Ready | Waiting inside queue |
| Unacked | Delivered but not fully acknowledged |

---
---

# ⭐ Bonus Challenge — Load Balancing & Multiple Queues

As part of the bonus challenge, additional RabbitMQ scenarios were implemented:

- Multiple Consumers
- Artificial processing delay
- Load balancing
- Multiple queue routing
- Competing consumers
- Queue-specific consumers

---

# 🍔 Food Order Queue System

Additional producer and consumer services were created to simulate a food ordering platform.

## Files

| File | Purpose |
|---|---|
| food_producer.py | Sends multiple food orders into queue |
| food_consumer.py | Multiple consumers process orders |
| multi_queue_producer.py | Sends messages into different queues |
| multi_queue_consumer.py | Processes queue-specific orders |

---

# 🧾 food_producer.py

This producer simulates restaurant orders.

## Example Food Types

```text
burger
pizza
salad
coke
fries
```

## Features

- Sends 100 messages
- Random food type generation
- High message throughput
- Simulates real traffic load

---

# 👨‍🍳 food_consumer.py

This consumer simulates kitchen workers processing orders.

## Features

- Multiple consumers
- Consumer ID display
- Delayed processing using:

```python
time.sleep(5)
```

- Manual acknowledgment using:

```python
ch.basic_ack()
```

## Example Output

```text
[Consumer 1] Processing order 15
[Consumer 2] Processing order 16
[Consumer 3] Processing order 17
```

---

# 📸 Bonus — Competing Consumers

RabbitMQ distributed messages automatically between multiple consumers.

## Observations

- Messages processed in parallel
- Workload balanced automatically
- Unacked messages increased during processing
- Queue throughput improved

![Bonus Load Balancing](screenshots/bonus-load-balancing.png)

---

# 🍕 Multiple Queue Routing

Additional queues were created to simulate category-based routing.

## Queues

```text
order.burger
order.pizza
order.coke
order.salad
order.fries
```

Each queue represents a different order category.

---

# 📸 Bonus — Multiple Queues

Different queues accumulated different amounts of messages.

This demonstrates queue separation and routing behavior.

![Multiple Queues](screenshots/bonus-multiple-queues.png)

---

# 📌 Bonus Observations

## Ready Messages

Messages waiting inside queue.

## Unacked Messages

Messages currently being processed by consumers.

## Competing Consumers

Multiple consumers compete for messages from the same queue.

## Queue Routing

Different queues can represent different services or departments.

Example:

| Queue | Department |
|---|---|
| order.burger | Burger kitchen |
| order.pizza | Pizza kitchen |
| order.coke | Drinks station |

---

# 🚀 Scaling Benefits

RabbitMQ allows horizontal scaling by adding more consumers.

Benefits:

- Faster processing
- Better throughput
- Distributed workload
- Improved fault tolerance
- Decoupled architecture

---

# 🧪 Practical Observations

## Producer Alone

- Messages accumulated in queue
- Ready count increased

## Consumer Alone

- Waited for incoming messages
- Queue remained empty

## Producer + Consumer Together

- Messages processed immediately
- Queue drained automatically

---

# 💡 Real World Use Cases

## Examples

1. E-Commerce Order Processing
2. Email Notification Systems
3. Banking Transactions
4. Microservices Communication
5. Log Processing Systems

---

# ✅ Conclusion

This project successfully demonstrates:

- RabbitMQ Queue System
- Producer / Consumer Architecture
- Asynchronous Messaging
- Queue Persistence
- HTTP API Messaging
- Dockerized RabbitMQ Environment

---

# 👨‍💻 Author

**Sagiv**

DevOps Course — RabbitMQ Assignment