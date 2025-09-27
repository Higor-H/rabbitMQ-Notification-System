import pika
import json

def callback_login(ch, method, properties, body):
    message = json.loads(body)
    user = message.get("user", "Desconhecido")
    print(f"[LOGIN] {user} acabou de fazer login!")

params = pika.URLParameters("amqps://pftqeips:eDIhslYwVKOaAaj_2ZppQlDnKOO1MV7g@jaragua.lmq.cloudamqp.com/pftqeips")
connection = pika.BlockingConnection(params)
channel = connection.channel()

channel.queue_declare(queue='login_queue ')
channel.basic_consume(queue='login_queue ', on_message_callback=callback_login, auto_ack=True)

print("Consumidor 1 aguardando mensagens...")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    print("\n[Consumidor 1] Parando...")
    channel.stop_consuming()
    connection.close()