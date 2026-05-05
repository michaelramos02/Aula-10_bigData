import os
# for sem try: encerra o código caso ocorra um erro

# for i in range(5):
#     total_produzido = float(input('Valor total de vendas: '))
#     funcionarios = int(input('Total de funcionários: '))
#     media_por_funcionario = total_produzido / funcionarios 
#     print(f'Média por funcionário: {media_por_funcionario:.2f}')


# for com try: nao encerra o código caso ocorra um erro
os.system('cls')
for i in range(5):
    try:
        total_produzido = float(input('\nValor total de vendas: '))
        funcionarios = int(input('\nTotal de funcionários: '))
        media_por_funcionario = total_produzido / funcionarios 
        print(f'\nMédia por funcionário: {media_por_funcionario:.2f}')
    except ValueError:
        print('\nDigite apenas números')
    except ZeroDivisionError:
        print('\nZero não é válido como valor')
    except KeyboardInterrupt: 
        print('Programa encerrado pelo usuário')

