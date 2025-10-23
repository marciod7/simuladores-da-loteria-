import random

print('Simulado da lotofácil'.center(50, '-'))
jogo_de_25_numeros = [1,2,3,4,5,6,7,8,9,10,
                      11,12,13,14,15,16,17,
                      18,19,20,21,22,23,24,25]
sorteio_do_jogo = random.sample(jogo_de_25_numeros, k=15)
sorteio_do_jogo.sort()
print(sorteio_do_jogo)
