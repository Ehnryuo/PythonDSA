print('   Controle de Terrenos  ')
print('\033[1;34m-=\033[m' * 20)
eba = float(input('Largura (m): '))
eba1 = float(input('Comprimento (m): '))


def area(s):
    print(f'A área de um terreno {eba}x{eba1} é de {s}m²')


area(eba * eba1)
