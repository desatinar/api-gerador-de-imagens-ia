from flask import Flask, request, jsonify
from app.facades import ImageGenerationFacade

app = Flask(__name__)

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
        avatar_description = ImageGenerationFacade.generate_art(prompt)

        return jsonify({"description":  avatar_description}), 200
    
    except Exception as e:
        print('API: Erro inesperado durante a execução: {e}')

        return jsonify({"error": "Ocorreu um erro interno no servidor"}), 500
    
if __name__ == '__main__':
    app.run(debug=True, port=5000)