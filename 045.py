import random
Lista = ['pedra', 'papel', 'tesoura']
jokenpo = str(input('Escolha entre : pedra, papel ou tesoura : ')).strip().lower()
eba = random.choice(Lista)
print(eba)
if jokenpo == 'pedra' and eba == 'tesoura':
    print('O adversário escolheu {}, \033[33mvoçê venceu!!'.format(eba))
elif jokenpo == 'pedra' and eba == 'papel':
    print('O adversário escolheu {}, \033[31mvoçê perdeu!!'.format(eba))
elif jokenpo == 'pedra' and eba == 'pedra':
    print('O adversário escolheu {}, \033[35mvoçês empataram !!'.format(eba))
elif jokenpo == 'papel' and eba == 'pedra':
    print('O adversário escolheu {}, \033[33mvoçê vendeu!!'.format(eba))
elif jokenpo == 'papel' and eba == 'tesoura':
    print('O adversário escolheu {}, \033[31mvoçê perdeu!!'.format(eba))
elif jokenpo == 'papel' and eba == 'papel':
    print('O adversário escolheu {}, \033[35mvoçês empataram!!'.format(eba))
elif jokenpo == 'tesoura' and eba == 'pedra':
    print('O adversário escolheu {}, \033[31mvoçê perdeu!!'.format(eba))
elif jokenpo == 'tesoura' and eba == 'papel':
    print('O adversário escolheu {}, \033[33mvoçê venceu!!'.format(eba))
elif jokenpo == 'tesoura' and eba == 'tesoura':
    print('O adversário escolheu {}, \033[35mvoçês empataram!!'.format(eba))
else:
    print('Opção invalida!!!!')
