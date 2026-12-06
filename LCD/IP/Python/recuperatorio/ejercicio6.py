def contar_positivos(xs:list[int])->int:
    contador:int = 0
    for numero in xs:
        if numero >0:
            contador = contador +1 

    return contador