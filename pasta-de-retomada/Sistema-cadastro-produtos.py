produtos = ["mouse", "teclado", "monitor"]
produtos_novos = ["placa de video", "16 RAM"]

produtos.extend(produtos_novos)
produtos.pop(0)
print(produtos[1])
print(produtos)
