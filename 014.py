temperatura = float(input('Qual a temperatura em graus Cº? : '))
f = 9 * temperatura / 5 + 32
print('A temperatura em Cº \033[1;33m{}\033[m equivale a \033[31m{}\033[m fahrenheit'.format(temperatura, f))
