import pika
import json

credentials = pika.PlainCredentials('user', 'pass')
parameters = pika.ConnectionParameters('localhost', credentials=credentials)
connection = pika.BlockingConnection(parameters)
channel = connection.channel()

mensajes = [
    {"queue": "receptor1_queue", "texto": "Hola receptor 1 - mensaje 1"},
    {"queue": "receptor2_queue", "texto": "Hola receptor 2 - mensaje 1"},
    {"queue": "receptor1_queue", "texto": "Hola receptor 1 - mensaje 2"},
    {"queue": "receptor2_queue", "texto": "Hola receptor 2 - mensaje 2"},
]

for msg in mensajes:
    channel.queue_declare(queue=msg["queue"])
    mensaje_json = json.dumps({"texto": msg["texto"]})
    channel.basic_publish(exchange='', routing_key=msg["queue"], body=mensaje_json)
    print(f"Mensaje enviado a {msg['queue']}: {msg['texto']}")

channel.exchange_declare(exchange='broadcast', exchange_type='fanout')
mensaje_broadcast = json.dumps({"texto": "Este mensaje es para todos"})
channel.basic_publish(exchange='broadcast', routing_key='', body=mensaje_broadcast)

print("Todos los mensajes enviados.")
connection.close()
