eba = str(input('Qual o seu nome completo? : ').strip())
dividido = eba.split()
print('\033[1;37mseu primeiro nome é {}'.format(dividido[0]))
print('\033[1;37mseu último nome é {}'.format(dividido[len(dividido)-1]))
