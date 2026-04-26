def leiaInt(ler):
    while True:
        try:
            num = int(input(ler))
        except (ValueError, TypeError):
            print('\033[1;41mERRO! digite um número inteiro válido!\033[m')
            continue
        except (KeyboardInterrupt):
            print('\033[1;41mPrograma interrompido pelo usuário!\033[m')
            return 0
        else:
            return num


def leiaFloat(ler):
    while True:
        try:
            num = float(input(ler))
        except (ValueError, TypeError):
            print('\033[1;41mERRO! digite um número real válido!\033[m')
            continue
        except (KeyboardInterrupt):
            print('\033[1;41mPrograma interrompido pelo usuário!\033[m')
            return 0
        else:
            return num


num = leiaInt('Digite um número inteiro: ')
num2 = leiaFloat('Digite um número real: ')
print(f'O valor inteiro digitado foi: {num} e o valor real foi: {num2}')
