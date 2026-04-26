dic = {}
lista = []
lista2 = []
count = cont = 0
while True:
    dic.clear()
    dic['Nome'] = str(input('Digite o nome do jogador: ')).strip().lower()
    dic2 = int(input(f'Quantas partidas {dic["Nome"]} jogou? '))
    for i in range(0, dic2):
        lista2.append(int(input(f'Quantos gols na partida {i}? ')))
    dic['Gols'] = lista2[:]
    dic['Total'] = sum(lista2)
    lista.append(dic.copy())
    while True:
        escolha = str(input('Deseja continuar [S/N] ')).strip().lower()[0]
        if escolha in 'SsNn':
            break
        print('Error! Tente novamente!')
    if escolha in 'Nn':
        break
print('\033[1;33m-=\033[m' * 25)
print('cod', end='')
for i in dic.keys():
    print(f'{i:<15}', end='')
print()
print('\033[1;33m-=\033[m' * 25)
for k, v in enumerate(lista):
    print(f'{k:>3} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
while True:
    busca = int(input('Buscar dados de qual jogador? (999 para interromper o programa) '))
    if busca == 999:
        break
    if busca >= len(lista):
        print(f'Erro! não existe jogador com código {busca}!')
    else:
        print(f' -- LEVANTAMENTO DO JOGADOR {lista[busca]["Nome"]}: ')
    for i, g in enumerate(lista[busca]["Gols"]):
        print(f'      No jogo {i + 1} fez {g} gols')
    print('\033[1;33m-=\033[m' * 25)
print('Programa finalizado!')
