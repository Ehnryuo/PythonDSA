eba = int(input('Digite um valor de 0 a 9999 : '))
a = eba // 1 % 10
b = eba // 10 % 10
c = eba // 100 % 10
d = eba // 1000 % 10
print('A unidade do valor inserido é de {}'.format(a))
print('a dezena do valor inserido é de {}'.format(b))
print('A centena do valor inserido é de {}'.format(c))
print('O milhar do valor inserido é de {}'.format(d))
