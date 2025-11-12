import requests

url = "https://randomuser.me/api/"

resposta = requests.get(url)
dados = resposta.json()

usuario = dados['results'][0]

nome = f"{usuario['name']['first']} {usuario['name']['last']}"
email = usuario['email']
pais = usuario['location']['country']

print(f"Nome: {nome}")
print(f"Email: {email}")
print(f"País: {pais}")
