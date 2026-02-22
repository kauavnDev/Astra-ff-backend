from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
# O CORS é a segurança que permite o seu site da Vercel conversar com este cérebro
CORS(app) 

@app.route('/')
def home():
    return jsonify({
        "status": "Online",
        "astra_msg": "Cérebro Python da Astra operante e aguardando prints do Free Fire!"
    })

# Rota futura onde vamos receber a imagem
@app.route('/ler-print', methods=['POST'])
def ler_print():
    return jsonify({"mensagem": "Em breve: OCR processando imagem..."})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
