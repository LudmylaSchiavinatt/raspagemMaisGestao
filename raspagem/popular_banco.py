import json
import requests

with open('data/catalogo.json', 'r', encoding='utf-8') as f:
    dados_raspados = json.load(f)

url_api = "http://127.0.0.1:8000/cultivares/lote/"

print("A enviar dados para a base de dados...")
resposta = requests.post(url_api, json=dados_raspados)

if resposta.status_code == 200:
    print(" Sucesso!", resposta.json())
else:
    print(" Erro:", resposta.status_code, resposta.text)