nota1 = float(input('Quanto voçê tirou na primeira prova? '))
nota2 = float(input('Quanto voçê tirou na segunda prova? '))
nota = nota1 + nota2 / 2
if nota <= 5.0:
    print('A sua média foi de {}, voçê foi reprovado!'.format(nota))
elif nota <= 6.9:
    print('A sua média foi de {}, voçê está de recuperação!'.format(nota))
elif nota >= 7.0:
    print('A sua média foi de {}, voçê foi aprovado!'.format(nota))
