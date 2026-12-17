nota_do_aluno = float(input('Digite a sua nota: '))


def verificar_nota(nota):
    resultado = 'Aprovado' if nota >= 7 else 'Reprovado'
    return resultado


resultado = verificar_nota(nota_do_aluno)

print(f'Resultado: {resultado}')
