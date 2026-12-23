def fatores_primos(numero):

    if type (numero) != int:
        raise TypeError

    if numero <= 0:
        raise ValueError

    fatores = []
    divisor = 2

    while divisor * divisor <= numero:
        if numero % divisor == 0:
            fatores.append(divisor)
            numero //= divisor
        else:
            divisor += 1

    if numero > 1:
        fatores.append(numero)

    return fatores
