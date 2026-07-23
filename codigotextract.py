import boto3
from botocore.exceptions import BotoCoreError, ClientError

def extract_text_from_image(image_path: str):
    """
    Lê uma imagem local e envia os bytes para o AWS Textract 
    para realizar a extração de texto (OCR).
    """
    # 1. Inicializa o cliente do AWS Textract
    # Certifique-se de que suas credenciais da AWS estejam configuradas 
    # (ex: via AWS CLI 'aws configure' ou variáveis de ambiente).
    textract_client = boto3.client('textract', region_name='us-east-1')

    try:
        # 2. Abre a imagem local e lê o conteúdo em bytes
        with open(image_path, 'rb') as image_file:
            image_bytes = image_file.read()

        print(f"Enviando '{image_path}' para o AWS Textract...")

        # 3. Chama a API detect_document_text do Textract
        response = textract_client.detect_document_text(
            Document={
                'Bytes': image_bytes
            }
        )

        print("\n--- TEXTO EXTRAÍDO ---")
        
        # 4. Itera sobre os blocos retornados pela API
        # Filtramos apenas por 'LINE' para obter o texto formatado por linhas
        extracted_lines = []
        for block in response.get('Blocks', []):
            if block['BlockType'] == 'LINE':
                line_text = block['Text']
                extracted_lines.append(line_text)
                print(line_text)

        print("----------------------\n")
        return extracted_lines

    except FileNotFoundError:
        print(f"Erro: O arquivo '{image_path}' não foi encontrado.")
    except (BotoCoreError, ClientError) as error:
        print(f"Erro na integração com a AWS: {error}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    # Substitua pelo nome/caminho da sua imagem local
    IMAGE_PATH = "lista.jpg"
    
    # Executa a extração
    extract_text_from_image(IMAGE_PATH)