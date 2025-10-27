import pika, json, os, time

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")

def callback(ch, method, properties, body):
    data = json.loads(body)
    print(f"[x] Recebido: {data}")

def start_consumer():
    while True:
        try:
            connection = pika.BlockingConnection(pika.ConnectionParameters(host=RABBITMQ_HOST))
            channel = connection.channel()
            channel.queue_declare(queue="mensagens")
            channel.basic_consume(queue="mensagens", on_message_callback=callback, auto_ack=True)
            print("👂 Aguardando mensagens...")
            channel.start_consuming()
        except Exception as e:
            print("Erro no consumidor:", e)
            time.sleep(5)

if __name__ == "__main__":
    start_consumer()
