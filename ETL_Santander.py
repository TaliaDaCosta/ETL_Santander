import pandas as pd
import openai
import json

openai_api_key = 'sk-proj-Axpiblablabla_' ## Aqui é onde fica a chave, mas pro segurança o github não permeite que eu divulgue hehe 
openai.api_key = openai_api_key

# --- ETAPA 1: EXTRACT (Local) ---

print("--- Iniciando Extração ---")

# Lê o CSV. O parâmetro orient='records' transforma o DataFrame diretamente
# numa lista de dicionários: [{'UserID': 1, 'Name': 'Naruto'}, ...]
try:
    users = pd.read_csv('SDW2023.csv').to_dict(orient='records')
    
    # Preparando a estrutura de dados (inicializando a lista de news vazia)
    for user in users:
        user['news'] = []
        
    print(f"{len(users)} usuários carregados do arquivo CSV.")
except FileNotFoundError:
    print("Erro: Arquivo SDW2023.csv não encontrado. Crie o arquivo antes de rodar.")
    users = []
print(users[0])



# --- ETAPA 2: TRANSFORM (Inteligência Artificial) ---

print("\n--- Iniciando Transformação (IA) ---")

def generate_ai_news(user):
    """Gera mensagem personalizada via OpenAI."""
    try:
        completion = openai.ChatCompletion.create(
            model="gpt-4", # Ou "gpt-3.5-turbo"
            messages=[
                {
                    "role": "system",
                    "content": "Você é um especialista em marketing bancário."
                },
                {
                    "role": "user",
                    "content": f"Crie uma mensagem para {user['Name']} sobre a importância dos investimentos (máximo de 100 caracteres)"
                }
            ]
        )
        return completion.choices[0].message.content.strip('\"')
    except Exception as e:
        print(f"Erro na API OpenAI para {user['Name']}: {e}")
        # Retorna uma mensagem genérica caso a IA falhe ou eu esteja sem créditos (como é o caso, estou sem créditos rsrs)
        return f"Olá {user['Name']}, invista no seu futuro!"

for user in users:
    # Chamando nossa amiga IA
    news_content = generate_ai_news(user)
    print(f"Gerado para {user['Name']}: {news_content}")
    
    # Estruturando o objeto da mensagem igual à API original faria
    user['news'].append({
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": news_content
    })


# --- ETAPA 3: LOAD (Carregamento Local) ---

print("\n--- Iniciando Carga (Salvando Arquivo) ---")

# Como a API está offline (ou eu falhei em conseguir acessá-la), salvei o resultado num arquivo JSON e verifiquei ao fim se estava correto.
# Isso simula o "banco de dados" atualizado.
output_file = 'etl_output.json'

with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(users, f, indent=2, ensure_ascii=False)

print(f"Processo concluído! Os dados foram salvos em '{output_file}'.")

# --- ETAPA 4: VERIFICAÇÃO ---

print('VERIFICANDO ARQUIVO .JSON GERADO')


# Nome (genérico) do arquivo que geramos no passo anterior
arquivo_json = 'etl_output.json'

print(f"--- Lendo o arquivo: {arquivo_json} ---\n")

try:
    # 1. Abrindo o arquivo em modo de LEITURA ('r' = read)
    with open(arquivo_json, 'r', encoding='utf-8') as f:
        # 2. Carregando o conteúdo do arquivo para uma variável Python
        dados_carregados = json.load(f)

    # 3. Exibindo os dados formatados (indent=2 organiza os níveis com espaços)
    # ensure_ascii=False garante que acentos apareçam corretamente (não como \u00e3)
    print(json.dumps(dados_carregados, indent=2, ensure_ascii=False))

    print("\n--- Verificação concluída com sucesso! ---")

except FileNotFoundError:
    print(f"Erro: O arquivo '{arquivo_json}' não foi encontrado. Rode o script de ETL primeiro.")
except json.JSONDecodeError:
    print("Erro: O arquivo existe, mas não é um JSON válido.")