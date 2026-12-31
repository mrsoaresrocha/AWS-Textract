# AWS Textract — OCR com Python

![AWS](https://img.shields.io/badge/AWS-Textract-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white)
![Python](https://img.shields.io/badge/Python-Boto3-3776AB?style=flat-square&logo=python&logoColor=white)

Laboratório desenvolvido no Bootcamp DIO para explorar a extração automatizada de texto de imagens utilizando o Amazon Textract. O projeto demonstra integração com APIs AWS e tratamento de erros em Python.

## Arquitetura

```mermaid
flowchart LR
    A[Imagem local] --> B[Python / Boto3]
    B --> C[Amazon Textract]
    C --> D[Blocos de texto LINE]
    D --> E[Saída no terminal]
```

## Implementação

- [codigotextract.py](codigotextract.py): leitura da imagem, chamada da API `DetectDocumentText`, filtragem dos blocos `LINE` e tratamento de falhas.
- Região configurada no código: `us-east-1`.

## Executar o laboratório

Pré-requisitos: Python 3, conta AWS e credenciais configuradas por meio de um perfil AWS CLI ou credenciais temporárias autorizadas a executar `textract:DetectDocumentText`.

```bash
git clone https://github.com/mrsoaresrocha/AWS-Textract.git
cd AWS-Textract
python3 -m venv .venv
source .venv/bin/activate
python -m pip install boto3
```

Coloque uma imagem de teste chamada `lista.jpg` no diretório do projeto ou ajuste a variável `IMAGE_PATH` no script. Execute:

```bash
python codigotextract.py
```

Exemplo ilustrativo de saída:

```text
--- TEXTO EXTRAÍDO ---
LISTA BÁSICA DE MATERIAIS ESCOLARES
VERSÃO - 6º ANO
1- CADERNO 10 MATÉRIAS
2- CANETAS ESFEROGRÁFICAS
----------------------
```

## Segurança e custos

- Não inclua chaves AWS ou documentos pessoais no Git.
- Utilize permissões mínimas e imagens de teste sem dados sensíveis.
- Chamadas ao Textract podem gerar cobranças. Consulte a tabela de preços antes de executar.

## Próximos passos

- Parametrizar caminho e região via CLI.
- Exportar resultados em JSON.
- Adicionar testes unitários com mocks do serviço AWS.

**Autor:** Marcelo Rocha · [Portfólio](https://github.com/mrsoaresrocha)
