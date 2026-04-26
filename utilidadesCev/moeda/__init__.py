def metade(n, show=False):
    f = n / 2
    return f if show is False else moeda(f)


def dobro(n, show=False):
    f = n * 2
    return f if show is False else moeda(f)


def aumento(n, taxa, show=False):
    f = n + (n * taxa/100)
    return f if show is False else moeda(f)


def diminuir(n, taxa, show=False):
    f = n - (n * taxa/100)
    return f if show is False else moeda(f)


def moeda(moeda=0, txt='R$'):
    return f'{txt}{moeda:.2f}'.replace('.', ',')


def resumo(n, taxa, taxa2):
    print('\033[1;34m-=\033[m' * 20)
    print('    RESUMO DO VALOR       ')
    print('\033[1;34m-=\033[m' * 20)
    print(f'Preço analisado: \t{moeda(n)}')
    print(f'Dobro do preço: \t{dobro(n, True)}')
    print(f'Metade do preço: \t{metade(n, True)}')
    print(f'{taxa}% de aumento: \t{aumento(n, taxa, True)}')
    print(f'{taxa2}% de redução: \t{diminuir(n, taxa2, True)}')
    print('\033[1;34m-=\033[m' * 20)
