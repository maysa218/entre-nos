
from flask import Flask
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

@app.route("/")
def inicio():
    return "Servidor Entre Nós funcionando!"

@app.route("/api/status")
def status():
    return {
        "mensagem": "Backend conectado com sucesso!",
        "status": "online"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)