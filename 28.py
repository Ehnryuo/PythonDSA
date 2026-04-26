import random
eba = ('1', '2', '3', '4', '5')
escolhido = random.choice(eba)
ad = input('Escolha um número de 1 a 5 : ')
if ad == escolhido:
    print('Você acertou, \033[1;32mparabéns!')
else:
    print('Voçê errou!! \033[1;31mque pena')
print(escolhido)
