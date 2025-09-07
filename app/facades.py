from . import services

class ImageGenerationFacade:
    """
    Padrão Facade: Fornede uma interface simples e unificada para as operações do subsistema de geração de imagem.
    """

    @staticmethod
    def generate_art(prompt: str):
        """
        O único método que o "mundo exterior" precisa conhecer.
        Nesta versão, ele constrói o prompt detalhado e o envia
        diretamente para o serviço de geração de imagem.
        """
        print("Facade: Recebida solicitação para gerar arte (Modo Direto).")

        artist_instructions = (
            f"pixel art avatar of {prompt}, 16-bit style, 64x64 resolution, "
            "vibrant 32-color palette, pastel and bright colors, "
            "chibi proportions with big sparkling eyes and rounded body, "
            "soft blocky shading with dithering, "
            "simple retro game background, "
            "inspired by Kirby, Stardew Valley, and Celeste sprites, digital art"
        )

        print("Facade: Encaminhando instruções diretas para o serviço de imagem (Hugging Face)...")
        image_path = services.generate_image_from_description(artist_instructions)

        return image_path