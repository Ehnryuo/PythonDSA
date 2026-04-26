count = c = masc = femi = 0
while True:
    idade = int(input('Digite a idade da pessoa: '))
    if idade >= 18:
        c += 1
    sexo = str(input('Digite o sexo da pessoa: [M/F] ')).strip()
    if sexo in 'Mm':
        masc += 1
    while sexo not in 'MmFf':
        print('Opção invalida, tente novamente!')
        sexo = str(input('Digite o sexo da pessoa: [M/F] ')).strip()
    if sexo in 'Ff':
        if idade < 20:
            femi += 1
    count += 1
    print(f'{count}ª pessoa registrada com sucesso!')
    print('\033[1;35m-=\033[m' * 25)
    escolha = str(input('Quer continuar? [S/N] ')).strip()
    if escolha in 'Nn':
        break
    while escolha not in 'SsNn':
        print('Opção invalida, tente novamente!')
        escolha = str(input('Quer continuar? [S/N] ')).strip()
print(f'Ao todo, há {c} pessoa(s) com mais de 18 anos!')
print(f'Foram cadastrados cerca de {masc} pessoas do gênero masculino!')
print(f'Cerca de {femi} mulheres tem menos de 20 anos!')
