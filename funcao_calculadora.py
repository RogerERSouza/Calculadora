from somar import somar
from subtrair import subtrair
from multiplicacao import multiplicar
from divisao import divisao
from potencia import potencia
from raizquadrada import raiz_quadrada

def calcular():
    print("\n=== CALCULADORA CIENTÍFICA ===")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Potência")
    print("6 - Raiz Quadrada")

    opcao = int(input("Escolha a operação (1 a 6): "))

    match opcao:
        case 1:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))
            print("Resultado:", somar(a, b))

        case 2:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))
            print("Resultado:", subtrair(a, b))

        case 3:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))
            print("Resultado:", multiplicar(a, b))

        case 4:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))
            print("Resultado:", divisao(a, b))

        case 5:
            a = float(input("Digite o número: "))
            b = float(input("Digite a potência: "))
            print("Resultado:", potencia(a, b))

        case 6:
            a = float(input("Digite o número: "))
            print("Resultado:", raiz_quadrada(a))

        case _:
            print("Opção inválida")

calcular()