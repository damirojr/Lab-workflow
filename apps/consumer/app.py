import json
import threading
import time

import pika
from flask import Flask, jsonify

app = Flask(__name__)

messages_processed = 0
messages_failed = 0
rabbitmq_connected = False

RABBITMQ_HOST = "rabbitmq"
QUEUE_NAME = "orders"


def callback(ch, method, properties, body):
    global messages_processed
    global messages_failed

    try:

        order = json.loads(body)

        print(
            f"Processing order "
            f"{order['order_id']} "
            f"amount={order['amount']}"
        )


        messages_processed += 1

        ch.basic_ack(
            delivery_tag=method.delivery_tag
        )

    except Exception as e:

        print(f"Error processing message: {e}")

        messages_failed += 1

        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )


def consume():
    global rabbitmq_connected

    while True:

        try:

            print(
                f"Connecting to RabbitMQ "
                f"({RABBITMQ_HOST})..."
            )

            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=RABBITMQ_HOST
                )
            )

            channel = connection.channel()

            channel.queue_declare(
                queue=QUEUE_NAME,
                durable=True
            )

            rabbitmq_connected = True

            print(
                f"Connected. "
                f"Listening queue '{QUEUE_NAME}'"
            )

            channel.basic_consume(
                queue=QUEUE_NAME,
                on_message_callback=callback
            )

            channel.start_consuming()

        except Exception as e:

            rabbitmq_connected = False

            print(
                f"RabbitMQ connection failed: {e}"
            )

            time.sleep(5)


@app.route("/")
def home():
    return jsonify({
        "application": "rabbit-consumer",
        "status": "running"
    })


@app.route("/health")
def health():

    if rabbitmq_connected:
        return "healthy", 200

    return "unhealthy", 500


@app.route("/ready")
def ready():

    if rabbitmq_connected:
        return "ready", 200

    return "not ready", 503


@app.route("/metrics")
def metrics():

    return jsonify({
        "messages_processed": messages_processed,
        "messages_failed": messages_failed,
        "rabbitmq_connected": rabbitmq_connected
    })


if __name__ == "__main__":

    consumer_thread = threading.Thread(
        target=consume,
        daemon=True
    )

    consumer_thread.start()

    app.run(
        host="0.0.0.0",
        port=8080
    )