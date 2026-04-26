arquimedes = float(input('Qual o valor da casa? : '))
salário = float(input('Qual o seu salário? : '))
anos = int(input('Em quantos anos voçê vai pagar ? : '))
calculo = arquimedes / (anos * 12)
teste = salário * 30 / 100
print('O valor da prestação mensal é de {:.2f}R$'.format(calculo))
if calculo <= teste:
    print('Voçê consegue pagar as prestações, emprestimo concedido!')
else:
    print('Voçê não consegue pagar as prestações, emprestimo negado!')

