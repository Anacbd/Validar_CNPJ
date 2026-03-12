def calcular_dv(cnpj_base):

    pesos1 = [5,4,3,2,9,8,7,6,5,4,3,2]
    pesos2 = [6,5,4,3,2,9,8,7,6,5,4,3,2]

    soma = 0

    for i in range(12):
        soma += int(cnpj_base[i]) * pesos1[i]

    resto = soma % 11

    if resto < 2:
        dv1 = 0
    else:
        dv1 = 11 - resto

    cnpj_base += str(dv1)

    soma = 0

    for i in range(13):
        soma += int(cnpj_base[i]) * pesos2[i]

    resto = soma % 11

    if resto < 2:
        dv2 = 0
    else:
        dv2 = 11 - resto

    return str(dv1) + str(dv2)