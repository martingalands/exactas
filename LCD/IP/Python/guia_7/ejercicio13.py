# 13. Recorrer una seq⟨Z⟩ y devolver la posici´on donde inicia la secuencia de n´umeros ordenada m´as larga. Si hay dos
# subsecuencias de igual longitud devolver la posici´on donde empieza la primera. La secuencia de entrada es no vac´ıa.
# problema pos secuencia ordenada mas larga (in s:seq⟨Z⟩) : Z {
# requiere: { |s| > 0 }
# asegura: { (res = i) ↔ (existe i, j ∈ Z tal que (0 ≤ i, j < (|s| − 1)) y i ≤ j y (para todo k tal que i ≤ k < j →
# s[k] ≤ s[k + 1]) y j-i+1 es m´aximo e i es el m´ınimo valor que lo cumple) }
# }


#hago un for i in range(len(s))
#agarro el i
#si s[i] > s[j]: entonces hago un for j in range(i,len(s)-1) y pos_inic_cand = i
#dentro de ese for meto un if s[j+1] >s [j]
#si se cumple entonces long_actual += 1 
#si long_actual > long_sec_mas_larga entonces actualizo pos_sec_inic_mas_larga = i y long_sec_mas_larga = long_actual

#que pasa si la secuencia se rompe? es decir, no tengo que el siguiente es mayor que el actual?
#



def pos_secuencia_mas_larga(s:list[int])->int:
    long_sec_mas_larga:int = 1      #siempre tiene que valer 1, para el caso de una secuencia de un solo numero
    pos_inic_mas_larga: int = 0     #idem pero para la posicion

    for i in range(len(s)):
        long_actual = 1

        j= i

        while j in range(i,len(s)-1) and s[j+1] > s[j]:         #debe haber una version con for pero me aburrí. necesito cortar con el recorrido, entonces uso while
            long_actual += 1
            j += 1

        #luego de terminar con el while, verificá que tu secuencia actual sea mas grande que la mejor que hay de momento

        if long_actual > long_sec_mas_larga:
            long_sec_mas_larga = long_actual
            pos_inic_mas_larga = i


    return pos_inic_mas_larga


#print(pos_secuencia_mas_larga([1,2,3,1,2,4,5,8,9]))
print(pos_secuencia_mas_larga([0,0,0,0,0]))

print(pos_secuencia_mas_larga([0,0,0,0,0]))



#------------RESUELTO CON CLAUDE----------------



#def pos_secuencia_mas_larga(s: list[int]) -> int:
    # long_max: int = 1
    # pos_max: int = 0
    # long_actual: int = 1
    # inicio_actual: int = 0

    # for i in range(1, len(s)):
    #     if s[i] > s[i - 1]:
    #         long_actual += 1          # la secuencia sigue creciendo
    #     else:
    #         long_actual = 1           # se cortó: arranca una nueva en i
    #         inicio_actual = i

    #     if long_actual > long_max:
    #         long_max = long_actual
    #         pos_max = inicio_actual

    # return pos_max


#se ve que la estructura del while es facilmente reemplazable por un for con un if dentro. no hacia falta hacer dos ciclos for, de hecho ni siquiera es recomendable.
#solo habia que recorrer una vez la lista, en caso de no cumplirse que el siguiente sea mayor al actual, entonces cambio el indice de inicio de la subsecuencia al valor de i, y continuo buscando subsecuencia en el sig. elem.

