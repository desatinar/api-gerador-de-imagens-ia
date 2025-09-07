from flask import Flask, request, jsonify, send_file
from app.facades import ImageGenerationFacade
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

@app.route("/generate", methods=['POST'])
def generate_art_endpoint():
    print('Requisição recebida')

    json_data = request.get_json()
    if not json_data or "prompt" not in json_data:
        print("Erro - JSON inválido ou 'prompt' ausente")
        return jsonify({'error': 'O corpo da requisição deve ser um JSON com a chave "prompt"'}), 400
    
    prompt = json_data['prompt']

    try:
        print(f'Chamando Facade com o prompt: "{prompt}')
        image_path = ImageGenerationFacade.generate_art(prompt)

        if not image_path:
            print("API: Erro ao retornar um caminho de imagem.")
            return jsonify({"error:" "Falha ao gerar imagem"}), 500
        
        print(f"Imagem gerada em '{image_path}'. Enviando arquivo para o cliente.")
        return send_file(image_path, mimetype='image/png')
    except Exception as e:
        print('API: Erro inesperado durante a execução: {e}')

        return jsonify({"error": "Ocorreu um erro interno no servidor"}), 500
    
if __name__ == '__main__':
    app.run(debug=True, port=5000)