import requests

cep = input("Digite o CEP (apenas números): ")

url = f"https://viacep.com.br/ws/{cep}/json/"

resposta = requests.get(url)
dados = resposta.json()

if 'erro' in dados:
    print("CEP não encontrado!")
else:
    print(f"Logradouro: {dados['logradouro']}")
    print(f"Bairro: {dados['bairro']}")
    print(f"Cidade: {dados['localidade']}")
    print(f"Estado: {dados['uf']}")
