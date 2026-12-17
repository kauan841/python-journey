nota_do_aluno = int(input('Digite a sua nota : '))



def verificar_nota (a):
    resultado = 'aprovado' if nota_do_aluno >= 7 else 'reprovado'
    return print(resultado)


verificar_nota(nota_do_aluno)
