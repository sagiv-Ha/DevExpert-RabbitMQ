import pika
import time
import sys

queue_name = sys.argv[1]

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)

channel = connection.channel()

channel.queue_declare(queue=queue_name)

print(f"Waiting for messages from {queue_name}...")

def callback(ch, method, properties, body):

    print(
        f"[{queue_name}] Received: {body.decode()}"
    )

    time.sleep(5)

    print(
        f"[{queue_name}] Finished processing"
    )

    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue=queue_name,
    on_message_callback=callback,
    auto_ack=False
)

channel.start_consuming()