from random import randint
from time import sleep
from operator import itemgetter
jogo = {'Jogador1': randint(1, 6),
        'Jogador2': randint(1, 6),
        'Jogador3': randint(1, 6),
        'Jogador4': randint(1, 6)}
lista = []
print('Valores sorteados:')
for k, v in jogo.items():
    print(f'{k} tirou {v} no dado')
    sleep(1)
fds = sorted(jogo.items(), key=itemgetter(1), reverse=True)
print('\033[1;33m-=\033[m' * 25)
print('Ranking dos vencendores!!')
for i, v in enumerate(fds):
    print(f'{i + 1}º lugar: {v[0]} com {v[1]}')
sleep(1)
