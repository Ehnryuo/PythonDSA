import random
eba = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
count = s = 0
computador = random.choice(eba)
print('\033[1;36mPar ou impar!!!\033[1;36m')
while True:
    escolha = int(input('\033[1;35mDigite um número: \033[m'))
    escolha2 = str(input('Par ou impar? ')).strip().upper()
    rapaz = escolha + computador
    print('\033[1;36m-=\033[m' * 25)
    print(f'Você escolheu {escolha}, já o computador escolheu {computador}, somando os dois números... {rapaz}')
    if escolha2 == 'PAR' and rapaz % 2 == 0:
        print('Deu par!! Você \033[1;34mVENCEU!!!!\033[m')
        count += 1
        print('\033[1;36m-=\033[m' * 25)
    elif escolha2 == 'PAR' and rapaz % 2 != 0:
        print('Deu impar!! você \033[1;31mperdeu...\033[m')
        print('\033[1;36m-=\033[m' * 25)
        print(f'\033[1;31mGame Over!\033[m você finalizou o programa com um total de {count} acertos')
        break
    elif escolha2 == 'IMPAR' and rapaz % 2 != 0:
        print('Deu impar!!, Você \033[1;34mVENCEU!!!!\033[m')
        count += 1
        print('\033[1;36m-=\033[m' * 25)
    elif escolha2 == 'IMPAR' and rapaz % 2 == 0:
        print('Deu par!!, você \033[1;31mperdeu...\033[m')
        print('\033[1;36m-=\033[m' * 25)
        print(f'\033[1;31mGame Over!\033[m você finalizou o programa com um total de {count} acertos')
        break
    else:
        print('Opção invalida!!!')
print('fim')
