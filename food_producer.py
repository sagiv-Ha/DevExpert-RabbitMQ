import pika
import json
import random
import time
from datetime import datetime

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)

channel = connection.channel()

channel.queue_declare(queue='orders')

foods = [
    "burger",
    "pizza",
    "salad",
    "coke",
    "fries"
]

for i in range(100):

    message = {
        "order_id": i,
        "food": random.choice(foods),
        "timestamp": datetime.now().isoformat()
    }

    channel.basic_publish(
        exchange='',
        routing_key='orders',
        body=json.dumps(message)
    )

    print(f"Sent order: {message}")

    time.sleep(0.5)

connection.close()