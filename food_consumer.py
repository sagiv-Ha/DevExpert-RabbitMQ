import pika
import json
import time
import sys

consumer_id = sys.argv[1]

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)

channel = connection.channel()

channel.queue_declare(queue='orders')

print(f"Consumer {consumer_id} waiting for orders...")

def callback(ch, method, properties, body):

    message = json.loads(body)

    print(
        f"[Consumer {consumer_id}] "
        f"Processing order {message['order_id']} "
        f"({message['food']})"
    )

    # Simulate slow processing
    time.sleep(3)

    print(
        f"[Consumer {consumer_id}] "
        f"Finished order {message['order_id']}"
    )

channel.basic_consume(
    queue='orders',
    on_message_callback=callback,
    auto_ack=True
)

channel.start_consuming()