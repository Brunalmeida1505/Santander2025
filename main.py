# import pandas as pd
# import openai

# openai_api_key = 'your-openai-api-key-here''

# openai.api_key = openai_api_key
# users = pd.read_csv('SDW2023.csv').to_dict(orient='records')

# for user in users:
#     user['news'] = []

# df = pd.DataFrame(users)
# print(df)

# def generate_ai_news(user):
#     completion = openai.chat.completions.create(
#         model="gpt-5.2",
#         messages=[
#             {"role": "developer",
#              "content": "Você é um especialista em marketing bancário"
#             },
#             {"role": "user", 
#              "content": f'Crie uma mensagem para o usuário {user["name"]} sobre a importância dos investimentos financeiros (máximo de 100 caracteres)'
#             }
#         ]
#     )
#     return completion.choices[0].message.content.strip('\"')

# for user in users:
#     news = generate_ai_news(user)
#     print(news)

import pandas as pd

users = pd.read_csv('Supermercado.csv', skipinitialspace=True).to_dict(orient='records')

for user in users:
    user['promo'] = []

df = pd.DataFrame(users)

def generate_ai_news(user):
    mensagens = {
        "Ana": "Somente hoje, arroz por apenas R$19,99! 🍚",
        "Joana": "Super oferta em feijão! Aproveite! 🫘",
        "Frederico": "Oportunidade única em carnes! 🥩",
        "Caio": "Toda sessão de limpeza com 15% de desconto! 🧼",
    }
    return mensagens.get(user['cliente'], f"{user['cliente']}")

for user in users:
    news = generate_ai_news(user)
    user['promo'] = news

df_final = pd.DataFrame(users)

df_final.to_csv('Supermercado_mensagens.csv', index=False, encoding='utf-8-sig')
print("\n" + "="*50)
print(df_final)