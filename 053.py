eba = str(input('Digite uma frase palíndromo : ')).strip().lower()
junto = eba.split()
viole = ''.join(junto)
inverso = ''
for l in range(len(viole) - 1, -1, -1):
    inverso += viole[l]
if inverso == viole:
    print('É um palíndromo')
else:
    print('Não é um palíndromo')






