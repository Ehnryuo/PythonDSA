peso = float(input('Qual o seu peso? '))
altura = float(input('Qual a sua altura? '))
imc = peso / altura ** 2
if imc < 18.5:
    print('Seu IMC é de {:.2f}, voçê está abaixo do peso!'.format(imc))
elif imc <= 25:
    print('Seu IMC é de {:.2f}, voçê está com o peso ideal!'.format(imc))
elif imc < 30:
    print('Seu IMC é de {:.2f}, voçê está com sobrepeso!'.format(imc))
elif imc < 40:
    print('Seu IMC é de {:.2f}, voçê está com obesidade!'.format(imc))
elif imc >= 41:
    print('Seu IMC é de {:.2f}, voçê está com obesidade mórbida!!!'.format(imc))


