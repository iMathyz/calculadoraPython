import operacoes

operacoes.exibirMenu()
opcao = input("Digite a opção referente a operação a ser realizada: ")
while opcao != "0":
    if opcao == "1":
        operacoes.somar()
    elif opcao == "2":
        operacoes.subtrair()
    elif opcao == "3":
        operacoes.multiplicar()
    elif opcao == "4":
        operacoes.dividir()
    elif opcao == "5":
        operacoes.potencia()
    else:
        print("ERRO: Digite um número correspondente a uma operação válida!")

    operacoes.exibirMenu()
    opcao = input("Digite a opção referente a operação a ser realizada: ")

print("Encerrando programa...")