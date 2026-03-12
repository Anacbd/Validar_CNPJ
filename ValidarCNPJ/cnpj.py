import re

def validar_cgc(cgc_input):

    if not cgc_input:
        return False

    # remove pontuação
    cnpj = re.sub(r'\D', '', cgc_input)

    # tamanho inválido
    if len(cnpj) != 14:
        return False

    # números repetidos
    if cnpj == cnpj[0] * 14:
        return False

    try:
        numeros = [int(d) for d in cnpj]
    except:
        return False

    # pesos primeiro DV
    pesos1 = [5,4,3,2,9,8,7,6,5,4,3,2]

    soma = sum(numeros[i] * pesos1[i] for i in range(12))

    resto = soma % 11

    if resto < 2:
        dv1 = 0
    else:
        dv1 = 11 - resto

    # pesos segundo DV
    pesos2 = [6,5,4,3,2,9,8,7,6,5,4,3,2]

    soma = sum(numeros[i] * pesos2[i] for i in range(13))

    resto = soma % 11

    if resto < 2:
        dv2 = 0
    else:
        dv2 = 11 - resto

    return dv1 == numeros[12] and dv2 == numeros[13]