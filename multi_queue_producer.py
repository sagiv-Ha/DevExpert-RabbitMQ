import pika
import random
import time
from datetime import datetime

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)

channel = connection.channel()

queues = [
    "order.burger",
    "order.pizza",
    "order.coke",
    "order.salad",
    "order.fries"
]

for queue in queues:
    channel.queue_declare(queue=queue)

for i in range(100):

    queue_name = random.choice(queues)

    message = (
        f"Order ID: {i} | "
        f"Type: {queue_name} | "
        f"Time: {datetime.now().isoformat()}"
    )

    channel.basic_publish(
        exchange='',
        routing_key=queue_name,
        body=message
    )

    print(f"Sent to {queue_name}: {message}")

    time.sleep(0.05)

connection.close()