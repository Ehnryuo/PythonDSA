print('\033[1;32mDigite o peso de 5 pessoas\033[m')
maior = 0
menor = 0
for i in range(1, 6):
    peso = float(input('Digite o peso da {}ª pessoa: '.format(i)))
    if i == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print('O maior peso digitado foi {}'.format(maior))
print('O menor peso digitado foi {}'.format(menor))
