from datetime import date
hoje = date.today().year
dic = {}
dic['Nome'] = str(input('Nome: ')).strip().lower()
dic['Ano'] = int(input('Ano de nascimento: '))
dic['Carteira de trabalho'] = int(input('Carteira de trabalho (Digite 0 se não tem) '))
if dic['Carteira de trabalho'] != 0:
    dic['Ano de contratação'] = int(input('Ano de contratação: '))
    dic['Salário'] = int(input('Salário: R$ '))
    idade = hoje - dic['Ano']
    dic['idade'] = idade
    dic['Aposentadoria'] = idade + dic['Ano de contratação'] + 35 - hoje
    print('\033[1;35m-=\033[m' * 25)
    print(dic)
for i, v in dic.items():
    print(f'{i} tem o valor de {v}')

