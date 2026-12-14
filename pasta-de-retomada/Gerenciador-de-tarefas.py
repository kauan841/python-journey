lista = []

tarefa_um = input('Digite a primeira tarefa : ')
tarefa_dois = input('Digite a segunda tarefa : ')
tarefa_três = input('Digite a terceira tarefa : ')

lista.append(tarefa_um)
lista.append(tarefa_dois)
lista.append(tarefa_três)
lista.insert(0,'arrumar a casa')
print(lista)