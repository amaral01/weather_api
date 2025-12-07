import requests
import pprint

api_key = "6f12c3a179824f91872145522250512"
link_api = "http://api.weatherapi.com/v1/current.json"

parametros = {
    "key":api_key,
    "q": "Blumenau",
    "lang": "pt"
}


resposta = requests.get(link_api, params=parametros)

if resposta.status_code == 200:
    dados_requisicao = resposta.json()



pprint.pprint(dados_requisicao)

temp = dados_requisicao["current"]["temp_c"]
descricao = dados_requisicao["current"]["condition"]["text"]
data = dados_requisicao["current"]["last_updated"]

print(f'Temperatura: {temp}')
print(f'Descripion:{descricao}')
print(f'Descripion:{data}')


#print(resposta._content)

#status code
#200 -> deu certo a requisição
#300-> redirecionada
#400-> não consequiu fazer a requisicao
#500-> deu erro no sistema

