import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import easyocr
import cv2
import numpy as np

app = Flask(__name__)
CORS(app)

# Inicializa o leitor com reconhecimento de números e letras
reader = easyocr.Reader(['pt', 'en'])

@app.route('/')
def home():
    return jsonify({"status": "Online", "msg": "IA Astra com Filtros Ativos!"})

@app.route('/ler-print', methods=['POST'])
def ler_print():
    if 'imagem' not in request.files:
        return jsonify({"erro": "Nenhuma imagem enviada"}), 400
    
    file = request.files['imagem']
    img_bytes = np.frombuffer(file.read(), np.uint8)
    image = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)

    # --- FILTROS DE VISÃO ASTRA ---
    # 1. Escala de cinza
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # 2. Aumentar o tamanho para a IA ver melhor
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    # 3. Filtro de nitidez e contraste (Binarização de Otsu)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # IA faz a leitura na imagem tratada
    resultados = reader.readtext(thresh)
    
    # Filtrar apenas textos que pareçam nomes (remover sujeira e números soltos)
    textos_limpos = []
    for res in resultados:
        txt = res[1].strip().upper()
        if len(txt) > 2: # Ignorar letras sozinhas ou sujeira de pixel
            textos_limpos.append(txt)
    
    # Formata a lista para o painel
    lista_final = ""
    # Pegamos os nomes que aparecem na lista de 1 a 12
    for i, nome in enumerate(textos_limpos[:12]):
        lista_final += f"{i+1} - {nome}\n"

    if not lista_final:
        return jsonify({"mensagem": "Não encontrei nomes claros", "times": ""})

    return jsonify({
        "mensagem": "Astra leu com sucesso!",
        "times": lista_final
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
