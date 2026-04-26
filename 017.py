import math
mat = float(input('Digite o valor do cateto oposto : '))
mate = float(input('Digite o valor do cateto adjacente : '))
hipo = math.hypot(mat, mate)
print('A hipotenusa vai medir {:.2f}'.format(hipo))
