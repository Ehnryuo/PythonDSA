print('\033[1;32mProgressão aritmética\033[m')
p = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))
termo = p
count = 1
total = 0
mais = 10
while mais != 0:
    total += mais
    while count <= total:
        print('{} -> '.format(termo), end='')
        termo += r
        count += 1
    mais = int(input('Voçê quer mostrar mais quantos termos? '))
print('fim')
