destinos = [
    ("Praia", 150.0, 3),
    ("Montanha", 220.0, 2),
    ("Campo", 100.0, 4)
]

def calcular_viagem(preco, dias):
    return preco * dias

for nome, preco, dias in destinos:
    print(f"{nome}: R$ {calcular_viagem(preco, dias):.2f}")

