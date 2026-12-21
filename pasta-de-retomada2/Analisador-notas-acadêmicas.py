alunos = [
    ("Carlos", 8.5),
    ("Maria", 6.0),
    ("Lucas", 9.0),
    ("Pedro", 5.5)
]


def verificar_situacao(nota):
    if nota >= 7.0:
        return "Aprovado"
    else:
        return "Reprovado"

#Aluno: Carlos | Nota: 8.5 | Situação: Aprovado
#Aluno: Maria | Nota: 6.0 | Situação: Reprovado
#Aluno: Lucas | Nota: 9.0 | Situação: Aprovado
#Aluno: Pedro | Nota: 5.5 | Situação: Reprovado

for aluno, nota in alunos:
    situacao = verificar_situacao(nota)
    print(f"Aluno: {aluno} | Nota: {nota} | Situação: {situacao}")

