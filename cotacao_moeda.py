import requests

moeda = input("Digite o código da moeda (ex: USD, EUR, GBP): ").upper()

url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"

resposta = requests.get(url)
dados = resposta.json()

chave = f"{moeda}BRL"

if chave in dados:
    cotacao = dados[chave]
    
    print(f"Moeda: {cotacao['name']}")
    print(f"Valor atual: R$ {float(cotacao['bid']):.2f}")
    print(f"Valor máximo: R$ {float(cotacao['high']):.2f}")
    print(f"Valor mínimo: R$ {float(cotacao['low']):.2f}")
    print(f"Data: {cotacao['create_date']}")
else:
    print("Moeda não encontrada!")
