import pika
import json
from datetime import datetime
import random
import time

# Connection to RabbitMQ
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)

channel = connection.channel()

# Create queue
channel.queue_declare(queue='events')

event_types = [
    "user_registered",
    "user_login",
    "password_reset",
    "user_logout"
]

# Send 10 messages
for i in range(10):

    message = {
        "username": f"user{i}",
        "event_type": random.choice(event_types),
        "timestamp": datetime.now().isoformat()
    }

    channel.basic_publish(
        exchange='',
        routing_key='events',
        body=json.dumps(message)
    )

    print(f"Sent: {message}")

    time.sleep(1)

connection.close()