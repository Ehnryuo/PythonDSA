from datetime import date
hoje = date.today().year
gênero = str(input('Seu sexo é masculino ou feminino? : ').strip())
if gênero == 'feminino':
    print('Voçê não precisa fazer alistamento')
else:
    ano = int(input('Qual o ano em que voçê nasceu? : '))
idade = hoje - ano
if idade < 18:
    eba = 18 - idade
    alista = hoje + eba
    print('Voçê tem {} anos, voçê vai se alistar daqui a {} ano(s)'.format(idade, eba))
    print('Seu alistamento será no ano de {}.'.format(alista))
elif idade == 18:
    print('Voçê já pode se alistar!')
elif idade > 18:
    pedro = idade - 18
    alist = hoje - pedro
    print('Voçê tem {} anos, já passou {} anos desde o período de alistamento!'.format(idade, pedro))
    print('Seu alistamento foi no ano de {}.'.format(alist))


