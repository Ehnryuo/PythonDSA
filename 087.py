lista = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
soma1 = soma2 = soma3 = 0
for i in range(0, 3):
    for c in range(0, 3):
        lista[i][c] = int(input(f'Digite um valor: '))
for i in range(0, 3):
    for c in range(0,3):
        print(f'[{lista[i][c]:^5}]', end='')
        if lista[i][c] % 2 == 0:
            soma1 += lista[i][c]
    print()
print(f'A soma de todos os valores pares são: {soma1}')
for i in range(0, 3):
    soma2 += lista[i][2]
print(f'A soma da 3ª coluna da matriz é: {soma2}')
print(f'O maior valor da segunda linha é: {max(lista[1])}')





