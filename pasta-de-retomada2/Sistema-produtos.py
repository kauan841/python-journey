lista = [
    'maçã','R$ 2,00 Kg',
    'banana','R$ 8,00 Kg',
    'lichia','R$ 20,00 Kg'
]

conversão_lista_tupla = tuple(lista)

for i in range(0, len(conversão_lista_tupla), 2):
    print(conversão_lista_tupla[i], conversão_lista_tupla[i + 1])