estoque = {
    "mouse": 10,
    "teclado": 5,
    "monitor": 3
}


opcao = input("Digite o nome do produto para consultar o estoque: ")

if opcao in estoque:
    print(f"O estoque de {opcao} é: {estoque[opcao]}")
else:
    print("Produto não encontrado.")