from fastapi import FastAPI, Body
import pika, json, os

from producer import send_message

app = FastAPI()

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/enviar")
def enviar_mensagem(data: dict = Body(...)):
    """
    Exemplo de corpo:
    {
        "nome": "João",
        "texto": "Olá mundo!"
    }
    """
    send_message(data)
    return {"status": "mensagem enviada", "conteudo": data}
