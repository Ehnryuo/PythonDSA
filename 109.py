from FUG import Enryu

perg = float(input('Digite o preço: '))
print(f'A metade de {Enryu.moeda(perg)} é {Enryu.metade(perg, True)}')
print(f'O dobro de {Enryu.moeda(perg)} é {Enryu.dobro(perg, True)}')
print(f'Aumentando 10%, temos {Enryu.aumento(perg, 10, True)}')
print(f'Diminuindo 13%, temos {Enryu.diminuir(perg, 13, True)}')
