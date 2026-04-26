eba = float(input('Qual a distância da viagem? '))
c = eba * 0.50
f = eba * 0.45
if eba <= 201:
    print('O valor a pagar é de \033[1;32m{:.2f}R$'.format(c))
else:
    print('O valor a pagar por viagens com mais de 200 km é de \033[1;32m{:.2f}R$'.format(f))
