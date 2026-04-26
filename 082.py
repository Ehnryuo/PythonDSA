lista1 = []
lista2 = []
lista3 = []
while True:
    enum = int(input('Digite um número: '))
    lista1.append(enum)
    if enum % 2 == 0:
        lista2.append(enum)
    else:
        lista3.append(enum)

    escolha = str(input('Você deseja continuar com o programa? [S/N] ')).strip().upper()[0]
    if escolha not in 'SsNn':
        print('Opção invalida, tente novamente!')
    elif escolha in 'Nn':
        print('\033[1;31mEncerrando o programa...\033[m')
        break
print('\033[1;36m-=\033[m' * 25)
print(f'A lista obtida com os valores digitados foram: {lista1}')
print(f'A lista contendo os números pares... {lista2}')
print(f'A lista contendo os números ímpares... {lista3}')
