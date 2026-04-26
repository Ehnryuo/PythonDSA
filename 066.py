s = count = 0
print('\033[1;33mDigite 999 para interromper o programa!!!!!!\033[m')
while True:
    n = int(input('Digite um número: '))
    if n == 999:
        break
    s += n
    count += 1
print(f'Ao todo, foram digitado(s) {count} números e a soma entre eles é de {s}')
