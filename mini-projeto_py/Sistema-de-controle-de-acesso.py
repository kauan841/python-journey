
usuarios = {
    "maria": "1234",
    "kauan": "555",
    "lucas": "2222"
}

while True:
    print("\n===== SISTEMA DE ACESSO =====")
    print("1 - Cadastro")
    print("2 - Login")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite seu nome: ").strip()
        senha = input("Digite sua senha: ").strip()

        if not nome or not senha:
            print("Os campos não podem ficar vazios!")
            continue

        if nome in usuarios:
            print("Esse usuário já está cadastrado!")
            continue

        usuarios[nome] = senha
        print("Cadastro realizado com sucesso!")

    elif opcao == "2":
        tentativas = 3
        logado = False

        while tentativas > 0:
            nome = input("Nome de usuário: ").strip()
            senha = input("Senha: ").strip()

            if not nome or not senha:
                print("Preencha os dois campos!")
                continue

            if nome in usuarios and usuarios[nome] == senha:
                print("Login realizado com sucesso!")
                logado = True
                break

            tentativas -= 1
            print(f"Dados incorretos! Tentativas restantes: {tentativas}")

        if not logado:
            print("Número máximo de tentativas atingido!")

    elif opcao == "3":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida!")
