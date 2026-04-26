p = ''
while True:
    t1 = ('Zero', 'Um', 'Dois', 'Três', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove', 'Dez', 'Onze', 'Doze', 'Treze',
    'Cartoze', 'Quinze', 'Dezesseis', 'Dezessete', 'Dezoito', 'Dezenove', 'Vinte')
    e = int(input('Digite um número de 0 a 20: '))
    while e > 20:
        print('Opção invalida, tente novamente! ')
        e = int(input('Digite um número de 0 a 20: '))
    while e < 0:
        print('Opção invalida, tente novamente! ')
        e = int(input('Digite um número de 0 a 20: '))
    print(f'Você digitou o número {t1[e]}')
    print('\033[1;36m-=\033[m' * 20)
    p = str(input('Você quer continuar com o programa? [S ou N] ')).strip().upper()
    print('\033[1;36m-=\033[m' * 20)
    while p not in 'SsNn':
        print('Opção invalida, tente novamente!!')
        p = str(input('Você quer continuar com o programa? [S ou N] ')).strip().upper()
    if p in 'Nn':
         break
print('FIM')
