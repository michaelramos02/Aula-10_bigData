import os

os.system('cls')
print('Cálculo de produtividade ===')

try:
    total_produzido = float(input('Valor total de vendas: '))
    funcionarios = int(input('Total de funcionários: '))
    media_por_funcionario = total_produzido / funcionarios 
    
except ValueError:
    print('Digite apenas números')
except ZeroDivisionError:
    print('Zero não é válido como valor')

#Se nao der erro, execute o else
else:
    print(f'Média por funcionário: {media_por_funcionario:.2f}')