s = 0
eita = 0
for i in range(1, 501, 2):
    if i % 3 == 0:
        s += i
        eita += 1
        print(i)
print('A soma dos {} multiplos de 3 é {}'.format(eita, s))
