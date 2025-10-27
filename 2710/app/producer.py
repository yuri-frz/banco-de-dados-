import pika, json, os, time

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")

def connect():
    """Tenta conectar ao RabbitMQ (aguardando se necessário)."""
    for _ in range(10):
        try:
            connection = pika.BlockingConnection(pika.ConnectionParameters(host=RABBITMQ_HOST))
            return connection
        except Exception as e:
            print("Aguardando RabbitMQ...", e)
            time.sleep(3)
    raise Exception("Não foi possível conectar ao RabbitMQ")

def send_message(message: dict):
    connection = connect()
    channel = connection.channel()
    channel.queue_declare(queue="mensagens")

    body = json.dumps(message)
    channel.basic_publish(exchange="", routing_key="mensagens", body=body)

    print(f"[x] Mensagem enviada: {body}")
    connection.close()
