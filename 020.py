import random
corno1 = str(input('Primeiro aluno : '))
corno2 = str(input('Segundo aluno : '))
corno3 = str(input('Terceiro aluno : '))
corno4 = str(input('Quarto aluno : '))
lista = [corno1, corno2, corno3, corno4]
random.shuffle(lista)
print('O aluno escolhido para foi respectivamente os alunos:')
print(lista)
