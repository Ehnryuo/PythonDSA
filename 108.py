from FUG import Enryu

perg = float(input('Digite o preço: '))
print(f'A metade de {Enryu.moeda(perg)} é {Enryu.moeda(Enryu.metade(perg))}')
print(f'O dobro de {Enryu.moeda(perg)} é {Enryu.moeda(Enryu.dobro(perg))}')
print(f'Aumentando 10%, temos {Enryu.moeda(Enryu.aumento(perg, 10))}')
print(f'Diminuindo 13%, temos {Enryu.moeda(Enryu.diminuir(perg, 13))}')
