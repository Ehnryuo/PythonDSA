from math import sin, cos, tan, radians
sekiro = float(input('Digite o ângulo : '))
shadow = sin(radians(sekiro))
dies = cos(radians(sekiro))
twice = tan(radians(sekiro))
print('O ângulo tem o seno de {:.2f}, o cosseno de {:.2f}, e a tangente de {:.2f}'.format(shadow, dies, twice))
