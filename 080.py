lista = []
for i in range(1, 6):
    enum = int(input('Digite um valor: '))
    if i == 1 or enum > lista[-1]:
        lista.append(enum)
        print('Item adicionado no final da lista...')
    else:
        pos = 0
        while pos < len(lista):
            if enum <= lista[pos]:
                lista.insert(pos, enum)
                print(f'Valor adicionado na posição {pos}...')
                break
            pos += 1
print(f'Os valores da lista são, respectivamente: {lista}')
