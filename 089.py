lista = []
while True:
    nome = str(input('Nome: ')).lower().strip()
    nota1 = int(input('Nota 1: '))
    nota2 = int(input('Nota 2: '))
    media = nota1 + nota2 / 2
    lista.append([nome, [nota1, nota2], media])
    escolha = str(input('Deseja continuar com o programa? [S/N] ')).upper().strip()[0]
    if escolha in 'Nn':
        break
print('\033[1;35m-=\033[m' * 30)
print(f'{"Num":<4}{"Nome":<10}{"Média":>8}')
print('\033[1;35m-=\033[m' * 30)
for i, a in enumerate(lista):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')
while True:
    print('\033[1;35m-=\033[m' * 30)
    opc = int(input('Quais notas você deseja ver? (999 para interromper) '))
    if opc == 999:
        break
    if opc <= len(lista) - 1:
        print(f'Notas de {lista[opc][0]} são {lista[opc][1]}')
print('Finalizando...')
