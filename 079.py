lista = []
while True:
    lista1 = int(input('Digite um valor: '))
    if lista1 not in lista:
        lista.append(lista1)
    else:
        print('Valor duplicado encontrado!!')
    escolha = str(input('Quer continuar com o programa? S/N? ')).upper().strip()
    if escolha in 'Nn':
        break
lista.sort()
print(f'Você digitou os valores {lista}')


