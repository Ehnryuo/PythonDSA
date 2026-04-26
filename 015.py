dias = float(input('Quantos dias voçê alugou o carro? : '))
km = float(input('Quantos km voçê percorreu? : '))
FUG = (60 * dias) + (0.15 * km)
print('Voçê alugou o carro por {} dias que resultaram em {}R$'.format(dias, FUG))
