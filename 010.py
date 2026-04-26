yoru = float(input('Digite a altura da parede : '))
baam = float(input('Digite a largura da parede : '))
noite = yoru * baam
tinta = noite / 2
print('O resultado da área foi de \033[1;35m{}\033[m, voçê precisará de \033[1;35m{}\033[m litros de tinta.'.format(noite, tinta))