#Cálculo de produtividade
#------------------------
import os

os.system('cls')
print('Cálculo de produtividade ===')

try:
    total_produzido = float(input('Valor total de vendas: '))
    funcionarios = int(input('Total de funcionários: '))
    media_por_funcionario = total_produzido / funcionarios 
    print(f'Média por funcionário: {media_por_funcionario:.2f}')
except ValueError:
    print('Digite apenas números')
except ZeroDivisionError:
    print('Zero não é válido como valor')