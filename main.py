import funcao_calculadora
import requests

url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
#requests = biblioteca para fazer requisições HTTP
# Permite acessar APIs (sites que retornam dados)


def cotacao_dolar():
    response = requests.get(url) #url = endereço da API requests.get() = faz uma requisição do tipo GET mesma coisa que abrir um nvavegador

    if response.status_code == 200: # status_code = código HTTP da resposta 404 é não encontrado, 500 erro no servidor
        data = response.json() #A API retorna texto em formato JSON
       
        dolar = data["USDBRL"]["bid"]  #guardo o valor
        return dolar
    else:
        return print("Erro ao buscar cotação")

if __name__ == "__main__":
    print("Iniciando Sistema...")
    funcao_calculadora.calcular()
    dolar = cotacao_dolar()
    print("Cotação do dolar é:", dolar)

