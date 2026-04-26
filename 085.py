lista = [[], []]
for i in range(1,8):
     eba = int(input('Digite um valor: '))
     if eba % 2 == 0:
        lista[0].append(eba)
        lista[0].sort()
     else:
         lista[1].append(eba)
         lista[1].sort()
print('\033[1;32m-=\033[m' * 20)
print(f'A lista contendo os valores pares são: {lista[0]}, já os valores ímpares são: {lista[1]}')
