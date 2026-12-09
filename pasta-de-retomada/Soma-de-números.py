numeros = range(1,101)
soma = 0


for numero in numeros:
    if numero % 2 == 0:
        print(f'a soma dos numeros pares é : {numero}')
        soma += numero
print(f'a soma total é : {soma}')