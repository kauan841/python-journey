# Solicite a nota de um aluno.
# Utilize o operador ternário para determinar se ele foi aprovado ou reprovado.
# Considere nota maior ou igual a 7 como aprovação.

nota = float(input("Digite a nota do aluno: "))

resultado = "Aprovado" if nota >= 7 else "Reprovado"
print(f"O aluno está {resultado}.")
