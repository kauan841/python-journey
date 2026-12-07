print('calculadora de divisão')

try:
    Numero_1 = int(input("me passe seu primeiro número : "))
    Numero_2 = int(input("me passe seu segundo número : "))


    conta_da_divisão = Numero_1 / Numero_2
    print(f'{Numero_1} / {Numero_2} = {conta_da_divisão}')

except ValueError:
    print("Digite apenas números inteiros.")

except ZeroDivisionError:
    print("Não é possível dividir por zero.")