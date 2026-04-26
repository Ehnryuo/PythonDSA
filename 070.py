c = count = barato = soma = 0
name = ''
print('Lojas \033[1;31mFUG\033[m')
while True:
    nome = str(input('Digite o nome do produto desejado: '))
    valor = int(input('Digite o valor do produto desejado: '))
    c += 1
    if c == 1:
        barato = valor
        name = nome
    if valor < barato:
        barato = valor
        name = nome
    print('\033[1;35m-=\033[m' * 20)
    soma += valor
    if valor >= 1000:
        count += 1
    escolha = str(input('Deseja continuar a listar as compras? [S/N] ')).strip()
    while escolha not in 'SsNn':
        print('Opção invalida, tente novamente!')
        escolha = str(input('Deseja continuar a listar as compras? [S/N] ')).strip()
    if escolha in 'Nn':
        print('Finalizando a lista de compras...')
        print('\033[1;35m-=\033[m' * 20)
        break
print(f'Ao todo, o seu carrinho de compras vai custar {soma:.2f}R$')
print(f'Cerca de {count} produtos custam o equivalente ou mais de 1.000R$')
print(f'O item mais barato de sua lista de compras é o produto chamado {name} custando {barato:.2f}R$')
