print('\033[1;34mDigite o nome, idade e sexo de 4 pessoas\033[m')
maior = 0
s = 0
c = 0
name = ''
for i in range(1, 5):
    al = str(input('Digite o nome da {}ª pessoa: '.format(i))).strip()
    se = int(input('Digite a idade da {}ª pessoa: '.format(i)))
    el = str(input('Digite o sexo da {}ª pessoa: [M/F] '.format(i))).strip()
    print('-=' * 40)
    s += se
    if i == 1 and el in 'Mm':
         maior = se
         name = al
    if el in 'Mm' and se > maior:
        maior = se
        name = al
    if el in 'Ff':
        if se < 20:
            c += 1
p = s / 4
print('A média de idade do grupo é de {}'.format(p))
print('A maior idade masculina registrada foi {}, e seu nome é {}'.format(maior, name))
print('Esse é o total de mulheres com menos de 20 anos: {}'.format(c))
