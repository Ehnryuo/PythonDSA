eba = int(input('Digite um ano : '))
if eba % 2 == 0:
    print('Esse ano \033[4;36mé\033[m um ano bissexto, {}'.format(eba))
else:
    print('Este \033[4;36mnão é\033[m um ano bissexto, {}'.format(eba))
