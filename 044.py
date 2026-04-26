custo = float(input('Qual o preço do produto? '))
print('''Escolha o método de pagamento
(1) á vista dinheiro / cheque
(2) á vista no cartão
(3) 2x no cartão
(4) 3x ou mais
\033[1;33mA opção 1, lhe concede 10% de desconto, a 2ª, 5% de desconto, a 3ª, preço normal, já a 4ª, 20% de juros!\033[m''')
escolha = int(input('Qual opção voçê quer? '))
desconto = custo - (custo * 10 / 100)
desconto2 = custo - (custo * 5 / 100)
juros = custo + (custo * 20 / 100)
pa = custo / 2
if escolha == 1:
    print('A opção 1 lhe concede 10% de desconto, o seu produto vai custar {}R$'.format(desconto))
elif escolha == 2:
    print('A opção 2 lhe concede 5% de desconto, o seu produto vai custar {}'.format(desconto2))
elif escolha == 3:
    print('A opção 3 não lhe concede desconto e nem juros! cada parcela custará {:.2f}'.format(pa))
elif escolha == 4:
    pedro = int(input('Quantas parcelas?'))
    p = custo / pedro
    print('A opção 4 tem 20% de juros! seu produto custará {}R$, Cada parcela custará {:.2f}R$'.format(juros, p))
else:
    print('Opção invalida!!')
