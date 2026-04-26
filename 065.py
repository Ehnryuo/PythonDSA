escolha = ''
count = 0
soma = 0
maior = 0
menor = 0
while escolha != 'N':
    e = int(input('Digite um número: '))
    count += 1
    escolha = str(input('Deseja continuar? \033[1;34m[S/N] \033[m')).strip().upper()
    if escolha == 'N':
        print('Finalizando o programa...')
    elif escolha == 'S':
        print('Continuando...')
    else:
        print('Opção invalida! \033[1;33mrepita o número por gentileza!\033[m')
        count -= 1
        soma -= e
    if count == 1:
        maior = e
        menor = e
    else:
        if e > maior:
            maior = e
        if e < menor:
            menor = e
    soma += e
media = soma / count
print('\033[1;31mfim\033[m')
print('Ao todo foram {} número(s) válidos digitados, a média desses números é de {}'.format(count, media))
print('O menor valor é {} e o maior valor é {}'.format(menor, maior))
