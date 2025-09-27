import pika
import json

def callback_log(ch, method, properties, body):
    message = json.loads(body)
    user = message.get("user", "Desconhecido")
    event = message.get("event", "desconhecido")
    print(f"[LOG] {user} executou o evento: {event}")

params = pika.URLParameters("amqps://pftqeips:eDIhslYwVKOaAaj_2ZppQlDnKOO1MV7g@jaragua.lmq.cloudamqp.com/pftqeips")
connection = pika.BlockingConnection(params)
channel = connection.channel()

channel.queue_declare(queue='log_queue ')
channel.basic_consume(queue='log_queue ', on_message_callback=callback_log, auto_ack=True)

print("Consumidor 2 aguardando mensagens...")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    print("\n[Consumidor 2] Parando...")
    channel.stop_consuming()
    connection.close()