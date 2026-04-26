def leiaDinheiro(ler):
    while True:
        num = str(input(ler)).replace(',', '.').strip()
        if num.isalpha() or num == '':
            print('\033[1;31mErro! Digite um número válido\033[m: ')
        else:
            return float(num)
