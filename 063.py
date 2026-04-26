print('\033[1;34m Sequência de fibonacci!!\033[m')
e = int(input('Quantos termos voçê deseja mostrar? '))
count = 3
f1 = 0
f2 = 1
print('{} -> {}'.format(f1, f2), end='')
while count <= e:
    f3 = f1 + f2
    print(' -> {}'.format(f3), end='')
    f1 = f2
    f2 = f3
    count += 1
print(' -> Fim')




