import os

os.system('cls')
print('Cálculo de produtividade ===')

try:
    total_produzido = float(input('Valor total de vendas: '))
    funcionarios = int(input('Total de funcionários: '))
    media_por_funcionario = total_produzido / funcionarios 

except Exception as e:
    print(f'Ops! erro nos valores de entrada: {e}')
except ValueError:
    print('Digite apenas números')
except ZeroDivisionError:
    print('Zero não é válido como valor')
else:
    print(f'Média por funcionário: {media_por_funcionario:.2f}')

#Exeecuta sempre. Com erro ou nao, o bloco finall sempre irá executar.
finally:
    print('Programa encerrado!')