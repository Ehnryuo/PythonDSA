eba = float(input('digite o valor do primeiro lado : '))
eba2 = float(input('digite o valor do segundo lado : '))
eba3 = float(input('digite o valor do terceito lado : '))
if eba <= eba2 + eba3:
    print('\033[35m voçê consegue sim formar um triângulo')
else:
    print('\033[1;31m Voçê não consegue formar um triângulo')
