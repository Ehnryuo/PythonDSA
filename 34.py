eba = float(input('Digite o seu salário? '))
c = eba * 10 / 100
f = eba * 15 / 100
if eba >= 1.250:
    print('Voçê recebeu um aumento de 10%,\033[1;32m {}R$.'.format(c))
if eba <= 1.250:
    print('Voçê recebeu um aumento de 15%,\033[1;32m {}R$.'.format(f))
