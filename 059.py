v1 = int(input('Digite o primeiro valor: '))
v2 = int(input('Digite o segundo valor: '))
escolha = 0
while escolha != 5:
    print('''[1] - soma
[2] - multiplicação
[3] - maior
[4] - novos números
[5] - sair do programa''')
    escolha = int(input('Qual opção voçê quer? '))
    if escolha == 1:
        s = v1 + v2
        print('A soma de {} + {} resultou em {}'.format(v1, v2, s))
    elif escolha == 2:
        m = v1 * v2
        print('A multiplicação de {} * {} resultou em {}'.format(v1, v2, m))
    elif escolha == 3:
        if v1 > v2:
            print('O valor de {} é maior que o valor de {}'.format(v1, v2))
        elif v1 == v2:
            print('Os dois valores são iguais!!')
        else:
            print('O valor de {} é maior que o valor de {}'.format(v2, v1))
    elif escolha == 4:
        v1 = int(input('Digite o primeiro valor: '))
        v2 = int(input('Digite o segundo valor: '))
    elif escolha == 5:
        print('Finalizando...')
    else:
        print('Opção invalida')
    print('\033[1;36m-=\033[m' * 20)
print('fim')
