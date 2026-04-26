print('\033[1;31mDigite um número negativo para interromper o programa!!!\033[m')
while True:
    m = int(input('Digite um número para mostrar sua tabuada: '))
    if m <= -1:
        print('\033[31mValor negativo encontrado... encerrando o programa!\033[m')
        break
    print('\033[1;36m-=\033[m' * 20)
    for i in range(1, 11):
        t = m * i
        print(f'{m} x {i} = {t}')
    print('\033[1;36m-=\033[m' * 20)
