print('\033[1;32mProgressão aritmética\033[m')
p = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))
count = 1
while count <= 10:
    print(' {} '.format(p), end='')
    p += r
    count += 1
print(' fim')
