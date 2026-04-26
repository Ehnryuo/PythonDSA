lista = []
lista2 = []
count = maior = menor = 0
while True:
    lista2.append(str(input('Digite um nome: ')).strip().lower())
    lista2.append(int(input('Digite o peso dessa pessoa: ')))
    count += 1
    if len(lista) == 0:
        maior = menor = lista2[1]
    else:
        if lista2[1] > maior:
            maior = lista2[1]
        if lista2[1] < menor:
            menor = lista2[1]
    lista.append(lista2[:])
    lista2.clear()
    escolha = str(input('Deseja continuar com o programa? [S/N] ')).strip().upper()[0]
    if escolha not in 'SsNn':
        print('\033[1;31mOpção invalida, tente novamente!\033[m')
    elif escolha in 'Nn':
        break
print('\033[1;33m-=\033[m' * 25)
print(f'Ao todo, foram cadastradas cerca de {count} pessoas')
print(f'O maior peso registrado foi de {maior} Kg. Da pessoa: ',end='')
for p in lista:
    if p[1] == maior:
        print(f'[{p[0]}] ',end='')
print()
print(f'O menor peso registrado foi de {menor} Kg. Da pessoa: ',end='')
for p in lista:
    if p[1] == menor:
        print(f'[{p[0]}] ',end='')
print()
