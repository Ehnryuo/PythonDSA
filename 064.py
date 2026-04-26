teste = 0
count = 0
soma = 0
print('\033[1;31m Digite 999 para parar o programa!!!!\033[m')
teste = int(input('Digite um número qualquer: '))
while teste != 999:
    soma += teste
    count += 1
    teste = int(input('Digite um número qualquer número qualquer: '))
    if teste == 999:
        print('Ao todo, você digitou {} números e a soma de todos eles são respectivamente: {}'.format(count, soma))
