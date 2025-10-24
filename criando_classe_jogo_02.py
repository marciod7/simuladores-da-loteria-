import random

class Lotofacil:
    """Simulador de jogo da Lotofácil"""
    def __init__(self):
        pass

    def sortear_jogo(self):
        lista = range(1, 26)
        numeros  = random.sample(lista, k=15)
        numeros.sort()
        print(f'Os números sorteados da Lotofácil são: {numeros}')

meu_palpite = Lotofacil()
print(meu_palpite.sortear_jogo())