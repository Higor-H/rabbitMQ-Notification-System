import pika
import time
import ssl
from faker import Faker
import json
import random

fake = Faker()

ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

params = pika.URLParameters("amqps://pftqeips:eDIhslYwVKOaAaj_2ZppQlDnKOO1MV7g@jaragua.lmq.cloudamqp.com/pftqeips")
params.ssl_options = pika.SSLOptions(ssl_context)
connection = pika.BlockingConnection(params)
channel = connection.channel()

channel.queue_declare(queue='login_queue ')
channel.queue_declare(queue='log_queue ')

eventos = ["user.login", "user.upload", "user.logout"]

try:
    for i in range(2000):
        message_dict = {
            "user": fake.first_name(),
            "event": random.choice(eventos),
            "timestamp": fake.iso8601()
        }

        message = json.dumps(message_dict)

        channel.basic_publish(exchange='',
                              routing_key='login_queue ',
                              body=message)

        channel.basic_publish(exchange='',
                              routing_key='log_queue ',
                              body=message)

        print(f'Produtor enviou: {message}')
        time.sleep(0.5)

finally:
    connection.close()