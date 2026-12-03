def absoluto(n:int)->int:
    if n<0:
        return -n
    else:
        return n


def ejercicio1(s:list[tuple[int,int]])->int:
    res: int = 0
    maximo: int = 0
    for i in range(len(s)):
        if i == 0:
            maximo = absoluto(s[i][0]*s[i][1])
        else:
            v_actual = absoluto(s[i][0]*s[i][1])
            if v_actual >= maximo:
                maximo = v_actual
                res = i
    return res


print(ejercicio1([(2,3),(-1,250),(34,-2)]))

#inicializo res = 0 (asegura que no falla cuando hay solo una tupla)
#agarro el primero
#multiplico ambos. guardo el resultado que es absoluto(s[i][0] * s[i][1]) y guardo el indice
#vuelvo a iterar
#si absoluto(tupla_actual) >= res entonces actualizo res y actualizo v_res
