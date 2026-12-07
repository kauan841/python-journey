try:
    logado = False

    usuario_correto = "kauan"
    senha_correta = "1234"

    usuario = input("Nome do usuário: ")
    senha = input("Senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        logado = True

    if logado is True:
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha incorretos!")

except ValueError:
    print("Ocorreu um erro!")