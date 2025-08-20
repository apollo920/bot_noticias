from flask import Flask, request, jsonify
import requests
from noticias import buscar_tecnologia, buscar_noticias_gerais
import os

WAHA_URL = os.getenv("WAHA_URL")
WAHA_INSTANCE = os.getenv("WAHA_INSTANCE")
DESTINO_CHATID = os.getenv("DESTINO_CHATID")

app = Flask(__name__)

def enviar_whatsapp(mensagem):
    """Envia mensagem para contato ou grupo"""
    payload = {
        "chatId": DESTINO_CHATID,  # já vem com @c.us ou @g.us
        "text": mensagem,
        "session": WAHA_INSTANCE
    }
    print("📤 Enviando payload para WAHA:", payload)  # Log para depuração
    try:
        r = requests.post(f"{WAHA_URL}/sendText", json=payload)
        print("📥 Resposta WAHA:", r.status_code, r.text)
        r.raise_for_status()
    except Exception as e:
        print(f"Erro ao enviar mensagem: {e}")


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    print("Mensagem recebida:", data)

    payload = data.get("payload", {})
    numero = payload.get("from", "")
    texto = payload.get("body", "").strip().lower()

    if not numero or not texto:
        return jsonify({"status": "erro", "mensagem": "JSON inválido"}), 400

    # Lógica de resposta
    if "tecnologia" in texto:
        resposta = "🔍 Notícias de Tecnologia:\n" + buscar_tecnologia()
        enviar_whatsapp(numero, resposta)
    elif "notícias" in texto:
        gerais = buscar_noticias_gerais()
        resposta = "🗞 Notícias Atualizadas:\n\n"
        for cat, conteudo in gerais.items():
            resposta += f"📍 {cat}:\n{conteudo}\n\n"
        enviar_whatsapp(numero, resposta)
    else:
        enviar_whatsapp(numero, "Envie 'tecnologia' ou 'notícias' para receber atualizações.")

    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(port=5000, host="0.0.0.0")
