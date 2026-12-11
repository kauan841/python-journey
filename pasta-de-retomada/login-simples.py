usuarios_e_senhas = {
    "kauan": "1234",
    "lucas": "555",
    "maria": "2222"
}

nome = input("Digite seu nome de usuário: ")
senha = input("Digite sua senha: ")

if nome in usuarios_e_senhas and usuarios_e_senhas[nome] == senha:
    print("Login realizado com sucesso!")
else:
    print("Nome de usuário ou senha incorretos.")
