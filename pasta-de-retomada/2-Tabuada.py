numero_da_tabuada = input('Digite o numero da sua tabuada : ')
tab = int(numero_da_tabuada)
print(f'a tabuada do {numero_da_tabuada}')

for i in range(1,11):
    print(f'{tab} X {i} = {tab * i}')