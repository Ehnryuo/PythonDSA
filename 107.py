from FUG import Enryu

perg = float(input('Digite o preço: '))
print(f'A metade de {perg} é {Enryu.metade(perg)}')
print(f'O dobro de {perg} é {Enryu.dobro(perg)}')
print(f'Aumentando 10%, temos {Enryu.aumento(perg, 10)}')
print(f'Diminuindo 13%, temos {Enryu.diminuir(perg, 13)}')
