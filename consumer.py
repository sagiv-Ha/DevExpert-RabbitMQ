import pika
import json

# Connection to RabbitMQ
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)

channel = connection.channel()

# Create queue
channel.queue_declare(queue='events')

print("Waiting for messages...")

# Function to process messages
def callback(ch, method, properties, body):

    body_text = body.decode()

    try:
        message = json.loads(body_text)

        username = message["username"]
        event_type = message["event_type"]
        timestamp = message["timestamp"]

        print(
            f"User {username} triggered "
            f"{event_type} at {timestamp}"
        )

    except json.JSONDecodeError:
        print(f"Received text message: {body_text}")


channel.basic_consume(
    queue='events',
    on_message_callback=callback,
    auto_ack=True
)

channel.start_consuming()