num = (int(input('Digite um número: ')),
       int(input('Digite mais um número: ')),
       int(input('Digite outro número: ')),
       int(input('Digite o último número: ')))
print(f'Você digitou os números {num}')
print(f'O número 9 foi digitado {num.count(9)} vezes')
if 3 in num:
    print(f'O número 3 foi digitado pela primeira vez na posição: {num.index(3)+1}')
else:
    print('Você não digitou nenhum número 3')
for i in num:
    if i % 2 == 0:
        print(f'Os números a seguir são pares: {i}')
