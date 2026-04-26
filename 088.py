from random import randint
from time import sleep
lista = []
jogos = []
tot = 1
eba = int(input('Quantos jogos você quer? '))
while tot <= eba:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
print('\033[1;33m-=' * 5, f'\033[1;36mSorteando {eba} jogos...', '\033[1;33m-=\033[m' * 5)
for i, l in enumerate(jogos):
    print(f'Jogo {i + 1}: {l}')
    sleep(1)
