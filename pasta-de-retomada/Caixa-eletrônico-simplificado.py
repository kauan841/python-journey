saldo = 500

while True:
    print("\n===== CAIXA ELETRÔNICO =====")
    print("1 - Consultar saldo")
    print("2 - Sacar")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print(f"Seu saldo atual é: R$ {saldo:.2f}")

    elif opcao == "2":
        dinheiro_sacado = float(input("Digite o valor que deseja sacar: R$ "))

        if dinheiro_sacado <= 0:
            print("Digite um valor maior que zero!")

        elif dinheiro_sacado > saldo:
            print("Saldo insuficiente!")

        else:
            saldo -= dinheiro_sacado
            print("Saque realizado com sucesso!")
            print(f"Saldo atualizado: R$ {saldo:.2f}")

    elif opcao == "3":
        print("Saindo do caixa eletrônico...")
        break

    else:
        print("Você não escolheu nenhuma opção válida!")
    

    
