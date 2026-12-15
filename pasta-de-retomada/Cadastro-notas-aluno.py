alunos = [
    ["Kauan", 8, 9],
    ["Maria", 7, 10],
    ["Lucas", 6, 8]
]

for aluno in alunos:
    nome = aluno[0]
    nota1 = aluno[1]
    nota2 = aluno[2]

    media = (nota1 + nota2) / 2

    print("--------------------")
    print(f"Aluno: {nome}")
    print(f"Primeira nota: {nota1}")
    print(f"Segunda nota: {nota2}")
    print(f"Média: {media}")