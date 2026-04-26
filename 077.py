count = 0
palavras = ('the', 'heart', 'moves', 'where', 'the', 'heart', 'wills',
            'do', 'ya', 'really', 'wanna', 'taste', 'it',
            'programador', 'python', 'curso', 'linguagem')
for i in palavras:
    print(f'A palavra {i} temos', end='')
    for L in i:
        if L .lower() in 'aeiou':
            print(f': {L}')
    print('\033[1;31m-=\033[m' * 20)
