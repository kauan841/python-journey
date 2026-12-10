while True:
    numero = int(input("Digite um número: "))

    if numero < 0:
        print("Número negativo ignorado!")
        continue

    elif numero == 0:
        print("Saindo do programa...")
        break

    else:
        print(f"Número positivo: {numero}")