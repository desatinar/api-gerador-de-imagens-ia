import datetime
import os
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

if not HUGGINGFACE_API_KEY:
    raise ValueError('Chave da API da Hugging Face não encontrada. Verifique o arquivo .env.')

def generate_image_from_description(description: str) -> str:
    """
    Utiliza o modelo de imagem da Hugging Face para gerar uma imagem a partir de um descrição.
    Salva localmente e retorna o caminho para o arquivo.
    """
    print(f'Gerando imagem...')

    API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
    headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}
    payload = {"inputs": description}

    try:
        response = requests.post(API_URL, headers=headers, json=payload)

        if response.status_code == 200:    
            output_dir = Path('generated_images')
            output_dir.mkdir(exist_ok=True)
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            image_path = output_dir / f'art_{timestamp}.png'

            with open(image_path, "wb") as f:
                f.write(response.content)

            print(f'Imagem salva com sucesso em: {image_path}')
            return str(image_path)
        else:
            print(f'Erro da API Hugging Face: {response.status_code} - {response.text}')
            return None
    except Exception as e:
        print(f'Erro ao fazer requisição para Hugging Face: {e}')
        return None
