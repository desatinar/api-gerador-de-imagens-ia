import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError('Chave da API do Google não encontrada. Verifique o arquivo .env.')

genai.configure(api_key=GOOGLE_API_KEY)
print("Google Generative AI configurado com sucesso.")

def generate_image_description(prompt: str) -> str:
    """
    Utiliza o modelo Gemini para criar uma descrição e detalhes de uma imagem a partir de um prompt simples.
    """
    print(f'Gerando a descrição do prompt: {prompt}')

    model = genai.GenerativeModel('gemini-1.5-flash')
    artistic_instructions = f"Um avatar pixelado no estilo 8-bit, baseado na seguinte ideia: '{prompt}'. Características obrigatórias: 1) Arte digital em pixels com resolução baixa (32x32 ou 64x64 pixels); 2) Cores vibrantes e limitadas (máximo 16 cores); 3) Sombreamento em blocos (dithering); 4) Fundo sólido ou padrão simples; 5) Foco em traços distintivos (cabelo, acessórios, expressão facial). Estilo referência: jogos retrô como Pokémon ou Final Fantasy."

    critic_prompt = f"Imagine uma obra de pixel art que foi criada seguindo exatamente estas instruções: '{artistic_instructions}'. Agora, descreva a imagem resultante com o máximo de detalhes. Descreva o personagem, as cores usadas, o estilo do sombreamento, o fundo e a sensação geral que a arte transmite. Não repita as instruções, apenas descreva a imagem final como se estivesse olhando para ela."

    try:
        response = model.generate_content(critic_prompt)
        description = response.text

        print('Descrição aprimorada gerada pela IA')
        return description
    except Exception as e:
        print(f"Erro de comunicação com a Google API: {e}")
        return "Ocorreu um erro ao gerar a descrição da imagem"
    
if __name__ == '__main__':
    print('Rodando teste com IA')

    test_prompt = 'um menino apaixonado pelo seu namorado'
    description_result = generate_image_description(test_prompt)

    print(description_result)