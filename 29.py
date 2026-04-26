eba = float(input('Qual a velocidade do carro? : '))
c = (eba-80) * 7
if eba >= 81:
    print('Você foi multado por ultrapassar os 80km/h, Voçê deverá pagar uma multa de {:.2f} reais'.format(c))
print('\033[1;35mTenha um bom dia!')
