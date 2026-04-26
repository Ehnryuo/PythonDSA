import random
a = 0
eba = ('1', '2', '3', '4', '5', '6', '7', '8', '9', '10')
escolhido = random.choice(eba)
ad = input('Escolha um número de 1 a 10 : ')
while ad != escolhido:
    a += 1
    ad = input('Voçê errou! tente novamente: ')
if ad == escolhido:
    print('Você acertou, \033[1;32mparabéns!')
print(escolhido)
print('Ao todo voçê precisou de {} tentativa(s)'.format(a + 1))
