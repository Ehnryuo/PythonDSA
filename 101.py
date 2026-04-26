def voto(ano):
    from datetime import date
    hoje = date.today().year
    idade = hoje - ano
    if idade < 16:
        return f'Você tem {idade} anos, você ainda não pode votar!'
    elif 16 <= idade < 18 or idade > 65:
        return f'Você tem {idade} anos, seu voto é opcional!'
    else:
        return f'Você tem {idade} anos, seu voto é obrigatório!!'


vote = int(input('Em que ano você nasceu? '))
print(voto(vote))
