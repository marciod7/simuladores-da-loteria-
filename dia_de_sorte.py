import random
print('Dia de Sorte'.center(50, '-'))

# Isso gera TODOS os números de 1 até 31 (o range para ANTES do 32)
lista_do_numero = range(1, 32)

lista_do_mes = ['janeiro', 'fevereiro', 'marco', 'abril', 'maio', 'junho',
                'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']

sortear_numero = random.sample(lista_do_numero, k=7)
sortear_numero.sort()
sortear_mes = random.choice(lista_do_mes)
print(f'\033[36mOs números sorteado da loteria Dia de Sorte é {sortear_numero}\033[m] \ne o mês sorteado é \033[31m{sortear_mes}\033[m]')