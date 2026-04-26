s = 0
c = 0
for i in range(1, 7):
    n = int(input('Digite o valor {} : '.format(i)))
    if n % 2 == 0:
        s = s + n
        c += 1
print('Há cerca de {} números pares, já o resultado é {}'.format(c, s))
