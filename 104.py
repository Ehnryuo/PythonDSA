def leiaInt(ler):
    while True:
        num = str(input(ler))
        if num.isnumeric():
            return num
        else:
            print('\033[1;31mErro! Digite um número válido\033[m: ')



num = leiaInt('Digite um número: ')
print(f'Você acabou de digitar o número {num}')
