def exibirMenu():
    print("1- Soma")
    print("2- Subtração")
    print("3- Multiplicação")
    print("4- Divisão")
    print("5- Potência")
    print("0- Sair")

def somar():
    print("Digite os dois números que devem ser somados: ")
    n1, n2 = map(float, input().split())
    print(n1 + n2)

def subtrair():
    print("Digite os dois números que devem ser subtraídos: ")
    n1, n2 = map(float, input().split())
    print(n1 - n2)

def multiplicar():
    print("Digite os dois números que devem ser multiplicados: ")
    n1, n2 = map(float, input().split())
    print(n1 * n2)

def dividir():
    print("Digite os dois números que devem ser divididos: ")
    n1, n2 = map(float, input().split())
    if n2 == 0.0:
        print("ERRO: Não é possível dividir por zero!")
        return
    print(n1 / n2)

def potencia():
    base = int(input("Informe a base: "))
    expoente = int(input("Informe o expoente: "))
    print(base ** expoente)