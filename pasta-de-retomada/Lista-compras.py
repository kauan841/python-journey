
entrada = input('Digite três produtos separados por vírgula: ')

if entrada.count(',') == 2:
   
    produtos_sujos = entrada.split(',')
    
    lista_produtos = [item.strip() for item in produtos_sujos]
    
    print('\nSua lista de compras:')
    for numero, produto in enumerate(lista_produtos, start=1):
        print(f'{numero}. {produto}')
        
    linha_unica = ' | '.join(lista_produtos)
    print(f'\nResumo: {linha_unica}')

else:
    print('Erro: Por favor, digite exatamente três produtos separados por vírgula.')
