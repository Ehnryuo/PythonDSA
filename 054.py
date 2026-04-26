from datetime import date
hoje = date.today().year
count = 0
c = 0
print('\033[36mDigite o ano de nascimento de sete pessoas\033[m')
for i in range(1, 8):
    eba = int(input('ano de nascimento da pessoa {}: '.format(i)))
    idade = hoje - eba
    if idade >= 18:
        count += 1
    else:
        c += 1
print('No total, cerca de {} pessoas já atingiram a maioridade '.format(count))
print('{} pessoa(s) ainda não atingiram a maioridade!'.format(c))
