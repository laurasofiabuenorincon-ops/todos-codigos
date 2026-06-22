import pika
import json

def individual_callback(ch, method, properties, body):
    mensaje = json.loads(body)
    texto = mensaje.get("texto", "")
    print("Receptor 1 - Mensaje individual:", texto)
    if "mensaje 1" in texto:
        print("Acción específica para mensaje 1")
    elif "mensaje 2" in texto:
        print("Acción específica para mensaje 2")
    else:
        print("Mensaje no reconocido")

def broadcast_callback(ch, method, properties, body):
    mensaje = json.loads(body)
    print("Receptor 1 - Mensaje broadcast:", mensaje)

credentials = pika.PlainCredentials('user', 'pass')
parameters = pika.ConnectionParameters('localhost', credentials=credentials)
connection = pika.BlockingConnection(parameters)
channel = connection.channel()

channel.queue_declare(queue='receptor1_queue')
channel.basic_consume(queue='receptor1_queue', on_message_callback=individual_callback, auto_ack=True)

channel.exchange_declare(exchange='broadcast', exchange_type='fanout')
result = channel.queue_declare(queue='', exclusive=True)
channel.queue_bind(exchange='broadcast', queue=result.method.queue)
channel.basic_consume(queue=result.method.queue, on_message_callback=broadcast_callback, auto_ack=True)

print("Receptor 1 esperando mensajes...")
channel.start_consuming()
