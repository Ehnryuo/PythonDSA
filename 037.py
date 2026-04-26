eba = int(input('Digite um valor : '))
print(('''Escolha a conversão :
(1) para binário
(2) para octal
(3) para hexadecimal'''))
guilha = int(input('Qual opção voçê quer? : '))
if guilha == 1:
    print('O valor {}, convertido para binário é {}'.format(eba, bin(eba)[2:]))
elif guilha == 2:
    print('O valor {}, convertido para binário é {}'.format(eba, oct(eba)[2:]))
elif guilha == 3:
    print('O valor {}, convertido para binário é {}'.format(eba, hex(eba)[2:]))
else:
    print('Opção inválida!')
