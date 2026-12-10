def es_bisiesto(año):
    """Divisible por 4, salvo los divisibles por 100 que no lo sean por 400."""
    return año % 4 == 0 and (año % 100 != 0 or año % 400 == 0)
