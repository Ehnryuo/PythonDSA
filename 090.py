dic = {}
dic2 = {}
dic['nome'] = str(input('Nome: ')).lower().strip()
dic2['nota'] = int(input('Média: '))
print(f'Nome: {dic["nome"]}')
print(f'Nota: {dic2["nota"]}')
if dic2['nota'] >= 7:
    print(f'A situação do aluno: \033[1;36m{dic["nome"]}\033[m é: \033[1;32maprovado!!\033[m')
else:
    print(f'A situação do aluno: \033[1;36m{dic["nome"]}\033[m é: \033[1;31mreprovado...\033[m')
