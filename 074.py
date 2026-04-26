from random import randint
count = maior = menor = 0
t2 = ()
while count != 5:
    t1 = randint(0, 10)
    t2 = t1
    count += 1
    print(t2, end=' ')
    if count == 1:
        maior = t2
        menor = t2
    if t2 > maior:
        maior = t2
    elif t2 < menor:
        menor = t2
print(f'\nO maior valor registrado é de {maior}, e o menor valor é de {menor}')
