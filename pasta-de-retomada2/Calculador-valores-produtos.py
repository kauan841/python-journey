produtos = [
    ("Teclado", 80.0, 2),
    ("Mouse", 45.0, 3),
    ("Monitor", 650.0, 1)
]


def calcular_subtotal(preco, quantidade):
    return preco * quantidade


total = 0

for nome, preco, quantidade in produtos:
    subtotal = calcular_subtotal(preco, quantidade)
    total += subtotal

    print(f"{nome}: R$ {subtotal:.2f}")

print(f"Total da compra: R$ {total:.2f}")