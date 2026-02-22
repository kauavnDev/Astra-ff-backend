import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
import pytesseract

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"status": "Online", "msg": "Motor Astra Light Ativo!"})

@app.route('/ler-print', methods=['POST'])
def ler_print():
    try:
        if 'imagem' not in request.files:
            return jsonify({"erro": "Sem imagem"}), 400
        
        file = request.files['imagem']
        img_bytes = np.frombuffer(file.read(), np.uint8)
        image = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)

        # Filtro de Visão: Cinza + Contraste Alto
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
        
        # Leitura rápida
        texto = pytesseract.image_to_string(gray)
        
        linhas = [l.strip() for l in texto.split('\n') if len(l.strip()) > 3]
        
        lista_final = ""
        for i, nome in enumerate(linhas[:12]):
            lista_final += f"{i+1} - {nome}\n"

        if not lista_final:
            return jsonify({"mensagem": "IA não detectou nomes. Verifique o brilho do print.", "times": ""})

        return jsonify({"mensagem": "Leitura concluída!", "times": lista_final})

    except Exception as e:
        return jsonify({"mensagem": f"Erro no motor: {str(e)}", "times": ""})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
