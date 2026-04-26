dic = {}
lista = []
count = cont = 0
dic['Nome'] = str(input('Digite o nome do jogador: ')).strip().lower()
dic['Jogos'] = int(input(f'Quantas partidas {dic["Nome"]} jogou? '))
for i in range(0, dic['Jogos']):
    lista.append(int(input(f'Quantos gols na partida {i}? ')))
    dic['Gols'] = lista
print('\033[1;33m-=\033[m' * 25)
for p, k in enumerate(lista):
    cont += k
dic['Total'] = cont
print(f'{dic}')
print('\033[1;33m-=\033[m' * 25)
for f, u in dic.items():
    print(f'O campo {f} tem o valor de {u}')
print('\033[1;33m-=\033[m' * 25)
print(f'O jogador {dic["Nome"]} jogou {dic["Jogos"]} partidas')
for i, v in enumerate(lista):
    print(f'=> Na partida {i}, fez {v} gol(s)')
    count += v
print(f'Foi um total de {count} gols')
