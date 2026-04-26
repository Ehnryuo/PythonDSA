from random import randint
numeros = []


def sorteio(r):
    cont = 0
    while True:
        eba = randint(1, 10)
        if eba not in numeros:
            numeros.append(eba)
            cont += 1
        if cont >= 5:
            break
    print(f'Sorteando 5 valores da lista: {r} PRONTO!!')

def somaPar(s):
    soma = 0
    for i in s:
        if i % 2 == 0:
            soma += i
    print(f'Somando os valores pares de {numeros}, temos {soma}')


sorteio(numeros)
somaPar(numeros)

