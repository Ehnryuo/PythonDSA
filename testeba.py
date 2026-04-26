def contar_notas_moedas(valor):
    notas = [100, 50, 20, 10, 5, 2]
    moedas = [1, 0.5, 0.25, 0.1, 0.05, 0.01]

    # Contar notas
    print("NOTAS:")
    for nota in notas:
        quantidade = int(valor / nota)
        print(quantidade, "nota(s) de R$", nota)
        valor -= quantidade * nota

    # Contar moedas
    print("MOEDAS:")
    for moeda in moedas:
        quantidade = int(valor / moeda)
        print(quantidade, "moeda(s) de R$", moeda)
        valor -= quantidade * moeda


# Obter o valor do usuário
valor = float(input())
contar_notas_moedas(valor)
