import sys
import requests

linha = "="*50
linha1 = "-"*36

def obter_cotacao_dolar():
    try:
        # API atualizada e funcional
        resposta = requests.get("https://economia.awesomeapi.com.br/json/last/USD-BRL")
        resposta.raise_for_status()
        dados = resposta.json()
        cotacao = float(dados["USDBRL"]["bid"])
        return cotacao
    except Exception as e:
        print("Erro ao obter cotação do dólar:", e)
        return None

def reais_p_dolar(reais, cotacao):
    return (reais / cotacao)

def dolar_p_reais(dolar, cotacao):
    return (dolar * cotacao)

def menu():
    print("\n   ___Conversor de Moedas___")
    print("___Escolha uma das opções abaixo___")
    print(linha1)
    print("1. Converter Real para Dólar")
    print("2. Converter Dólar para Real")
    print("3. Sair")

def conversor_moedas():
    print("Buscando cotação atual...")
    cotacao = obter_cotacao_dolar()
    
    if cotacao is None:
        print("Não foi possível obter a cotação. Verifique sua conexão!")
        return
    
    print(f"\nCotação atual do Dólar: R${cotacao:.2f}")

    while True:
        menu()
        opcao = input("Digite a opção desejada: ")
        print(linha)
        
        if opcao == "1":
            reais = float(input("Digite o valor em Reais: R$"))
            dolar = reais_p_dolar(reais, cotacao)
            print(f"R${reais:.2f} equivale a U$${dolar:.2f}")
            print("\nPressione Enter para finalizar!")
            input()
            sys.exit()
            
        elif opcao == "2":
            dolar = float(input("Digite o valor em Dólares: U$$"))
            reais = dolar_p_reais(dolar, cotacao)
            print(f"U$${dolar:.2f} equivale a R${reais:.2f}")
            print("\nPressione Enter para finalizar!")
            input()
            sys.exit()
            
        elif opcao == "3":
            print("Encerrando o programa...")
            input("\nPressione Enter para finalizar!")
            sys.exit()
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    conversor_moedas()