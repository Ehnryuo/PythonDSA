from datetime import date
idade = int(input('Qual seu ano de nascimento? :'))
hoje = date.today().year
ano = hoje - idade
if ano <= 9:
    print('Mirim')
elif ano <= 14:
    print('Infantil')
elif ano <= 19:
    print('Junior')
elif ano == 20:
    print('Sênior')
elif ano >= 21:
    print('Master')

