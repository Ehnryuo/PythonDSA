eba = float(input('digite o valor do primeiro lado : '))
eba2 = float(input('digite o valor do segundo lado : '))
eba3 = float(input('digite o valor do terceito lado : '))
if eba < eba2 + eba3 and eba2 < eba + eba3 and eba3 < eba + eba2:
    print('\033[35m voçê consegue sim formar um triângulo')
    if eba == eba2 == eba3:
        print('O triângulo é equilátero')
    elif eba != eba2 != eba3 != eba:
        print('O triângulo é escaleno')
    else:
        print('O triângulo é isóceles')
else:
    print('\033[1;31m Voçê não consegue formar um triângulo')
