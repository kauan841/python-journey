lista = ['kauan', 'lucas', 'maria']

try:
    nome = None

    if nome is None:
        print("Nome ainda não informado")

    nome = input("Qual é seu nome? ")

    if nome is not None:
        print("Nome informado com sucesso!")

    if nome in lista:
        print("Você entrou no sistema!")
    else:
        print("Usuário não encontrado!")

except ValueError:
    print("Ocorreu um erro!")