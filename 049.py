valor = int(input('Digite um valor : '))
for i in range(1, 11):
    s = valor * i
    print('{} x {:2}, é = {}'.format(valor, i, s))
