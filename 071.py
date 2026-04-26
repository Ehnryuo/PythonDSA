count = 0
print('Banco \033[1;35mFUG\033[m')
eba = int(input('Digite um valor a ser sacado: '))
ced = 50
while True:
    if eba >= ced:
        eba -= ced
        count += 1
    else:
        if count > 0:
            print(f'total de {eba} cédulas de {ced} ')
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1
        count += 0
        if eba == 0:
            break
print('Fim')

