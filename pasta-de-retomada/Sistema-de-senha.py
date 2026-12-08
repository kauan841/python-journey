senha_correta = 123456

while True:
    senha = int(input("me passe a senha correta : "))
    if senha == senha_correta:
        print('você entrou no sistema')
        break
    else:
        print("você digitou a senha errada" )
    