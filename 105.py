dic = {}


def notas(*v, sit=False):
    """
    --> Função que analisa a nota de diversos alunos.
    :param v: Uma ou mais notas dos alunos (aceita várias).
    :param sit: Valor opcional, indica a situação do aluno.
    :return: Retorna o dicionário contendo as informações da turma.
    """
    dic['Total'] = len(v)
    dic['Maior'] = max(v)
    dic['Menor'] = min(v)
    dic['Media'] = sum(v) / len(v)
    if sit:
        if dic['Media'] >= 7:
            dic['Situação'] = 'Boa'
        elif dic['Media'] >= 5:
            dic['Situação'] = 'Razoável'
        elif dic['Media'] < 5:
            dic['Situação'] = 'Ruim'
    return dic


resp = notas(3.5, 10, 6.5, 4.2, 7, sit=True)
print(resp)
