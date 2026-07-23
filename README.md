# Projeto de OCR com AWS Textract - Bootcamp DIO

Este projeto faz a extração de texto de imagens utilizando o serviço **AWS Textract** com Python.

## 📋 Pré-requisitos

1. Python 3.8+ instalado.
2. Conta ativa na **AWS**.
3. AWS CLI configurado com suas chaves de acesso (`aws configure`).

## 🚀 Como Executar

1. Clone o repositório:
   ```bash
   git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
   cd seu-repositorio
Instale as dependências:
bash
pip install -r requirements.txt
Coloque a imagem desejada no diretório do projeto (ex: lista.jpg).

Execute o script:

Bash
python detect_text.py

Exemplo de Saída Esperada
Ao processar a imagem lista.jpg, o AWS Textract retorna o texto linha por linha:

Plaintext
LISTA BÁSICA DE MATERIAIS ESCOLARES
VERSÃO - 6º ANO
1- CADERNO 10 MATÉRIAS
2-CANETAS ESFEROGRÁFICAS (CORES VARIADAS)
3- LÁPIS INFINITO
...

---

### Resultado que o AWS Textract vai extrair da sua imagem `lista.jpg`:
> **LISTA BÁSICA DE MATERIAIS ESCOLARES**
> **VERSÃO - 6º ANO**
> 1- CADERNO 10 MATÉRIAS
> 2-CANETAS ESFEROGRÁFICAS (CORES VARIADAS)
> 3- LÁPIS INFINITO
> 4- BORRACHA
> 5- KIT DE MARCA TEXTOS
> 6- POST-IT
> 7-ESTOJO
> 8- FITA CORRETIVA
> 9- COLA
> 10-TESOURA
> 11- CANETINHAS HIDROGRÁFICAS
> 12- AGENDA
> 13- MOCHILA
