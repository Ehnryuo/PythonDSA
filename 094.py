dic = {}
lista = []
cont = count = 0
while True:
    dic.clear()
    dic['Nome'] = str(input('Nome: ')).strip().lower()
    while True:
        dic['Sexo'] = str(input('Sexo: [M/F] ')).strip().upper()[0]
        if dic['Sexo'] in 'MmFf':
            break
        print('Erro, Tente novamente')
    dic['Idade'] = float(input('Idade: '))
    count += dic['Idade']
    lista.append(dic.copy())
    while True:
        escolha = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        if escolha in 'SsNn':
            break
        print('Error!, tente novamente!')
    if escolha in 'Nn':
        break
print('\033[1;35m-=\033[m' * 20)
media = count / len(lista)
print(f'O grupo tem cerca de {len(lista)} pessoas')
print(f'A média de idade do grupo é de {media:5.2f}')
print(f'As mulheres cadastradas foram: ', end='')
for v in lista:
    if v['Sexo'] in 'Ff':
        print(f'{v["Nome"]} ', end='')
print()
for v in lista:
    if v['Idade'] > media:
        print('    ')
        for k, v in v.items():
            print(f'{k} = {v}; ', end='')
        print()
print('Encerrado!')
