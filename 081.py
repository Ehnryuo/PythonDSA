lista = []
while True:
    enum = int(input('Digite um valor: '))
    lista.append(enum)
    escolha = str(input('Quer continuar o progama? [S/N] ')).strip().upper()[0]
    if escolha in 'Nn':
        print('\033[1;36m-=\033[m' * 20)
        break
    elif escolha not in 'SsNn':
        print('Opção invalida, tente novamente!')
print(f'A lista obtida é {lista}, foram cerca de \033[1;35m{len(lista)}\033[m valores digitados')
lista.sort(reverse=True)
print(f'A lista de forma decrescente é {lista}')
if 5 not in lista:
    print('O valor 5 \033[1;31mnão\033[m foi encontrado na lista')
else:
    print('O valor 5 foi \033[1;35msim\033[m encontrado na lista')
