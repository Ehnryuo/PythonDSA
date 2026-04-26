def escreva(linha):
    s = len(linha)
    print('-' * s)
    print(linha)
    print('-' * s)


def helper(ler):
    while True:
        print('\033[1;45m', end='')
        escreva('Sistema de ajuda PyHelp!!')
        print('\033[m', end='')

        perg = str(input(ler))
        if perg in 'fim'.lower():
            print('Finalizando o programa!!')
            break
        print('\033[1;46m', end='')
        escreva(f'Acessando o manual do comando {perg}')
        print('\033[1;46m', end='')
        print('\033[1;32;40m', end='')
        help(perg)
        print('\033[m', end='')


perg = (helper('Função ou biblioteca? '))
