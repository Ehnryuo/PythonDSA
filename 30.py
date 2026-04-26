eba = int(input('Digite um número : '))
if eba % 2 == 0:
    print('O valor {} é \033[1;34mpar'.format(eba))
else:
    print('O valor {} é \033[1;34mimpar'.format(eba))
