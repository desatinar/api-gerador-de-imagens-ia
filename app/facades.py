from . import services

class ImageGenerationFacade:
    """
    Padrão Facade: Fornede uma interface simples e unificada para as operações do subsistema de geração de imagem.
    """

    @staticmethod
    def generate_art(prompt: str) -> str:
        print("Facade: Solicitação para gerar imagem")
        print("Facade: Encaminhado para o serviço de IA")

        description = services.generate_image_description(prompt)

        print("Facade: Retorno do resultado do serviço")

        return description
    

if __name__ == '__main__':
    print('Teste Facade')
    
    test_prompt = 'uma borboleta com capacete de foguete'
    final_result = ImageGenerationFacade.generate_art(test_prompt)
    
    print(final_result)