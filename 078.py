lista = []
for i in range(0, 5):
    lista.append(int(input(f'Digite um número para a posição {i}: ')))
print(f'O maior valor encontrado na lista foi o valor: {max(lista)} na posição ')
for i, v in enumerate(lista):
    if v == max(lista):
        print(f'{i}...', end='')
print()
print(f'O menor valor encontrado na lista foi o valor: {min(lista)} na posição ')
for i, v in enumerate(lista):
    if v == min(lista):
        print(f'{i}...', end='')
