# problema ventana_estable (in lecturas: seq⟨Z⟩, in umbral: Z) : Z×Z {
#   requiere: {|lecturas| ≥ 1.}
#   requiere: {umbral ≥ 0.}
#   asegura: {0 ≤ res_0 ≤ res_1 < |lecturas|.}
#   asegura: {Para todo i, j entre res_0 y res_1 (inclusive), |lecturas[i] - lecturas[j]| ≤ umbral.}
#   asegura: {Para todo a, b con 0 ≤ a ≤ b < |lecturas| tales que para todo i, j entre a y b se cumple |lecturas[i] - lecturas[j]| ≤ umbral, vale b - a ≤ res_1 - res_0.}
#   asegura: {Para todo a < res_0, la subsecuencia de lecturas entre a y a + (res_1 - res_0) no cumple que para todo par de sus elementos la diferencia sea ≤ umbral.}
# }

#(res_0,res_1). res_0 y res_1 son dos posiciones
#len(lecturas) > res_1 >= res_0 >= 0
#res_0 y res_1 son las posiciones de los bordes de una ventana de mediciones, entonces dentro de esa ventana siempre estoy debajo del umbral para cualquier par de mediciones
#sean a y b los limites del umbral, vale que b - a es mas chico que la diferencia de las posiciones de la ventana de mediciones



ventana_prueba = [1,2,6,8,9,6,9,69,8,56,9,9,9,6,9,6]
umbral_prueba = 3


#agarro la primer medicion, veo que esté debajo del umbral. si lo está, entonces continuo, si no, vuelvo a comenzar la posicion res_0 inicial

# def ventana_estable(lecturas:list[int],umbral:int)->tuple[int,int]:

#     long_mejor_ventana:int = 1
#     res_0:int = 0
#     res_1:int = 0

#     for l in range(len(lecturas)):
#         medicion_inicial:int = lecturas[l]
        
#         long_actual:int = 0

#         for j in range(l,len(lecturas)):
#             medicion_actual:int = lecturas[j]

#             #si tengo que medicion_inicial = 10 y el umbral es 2 entonces la siguiente solo puede estar en 12 o en 8
#             if (medicion_inicial +umbral >= medicion_actual) and (medicion_inicial - umbral <= medicion_actual):
                
#                 long_actual += 1

#                 if long_actual > long_mejor_ventana:
#                     res_0 = l       
#                     res_1 = j
#                     long_mejor_ventana = long_actual    #si la longitud que vengo recorriendo es mejor que la que ya tengo, entonces actualizo la long de mi mejor ventana

#                 medicion_inicial = lecturas[j] #actualizo para siempre comparar contra el anterior

#             else:
#                 long_actual = 1

#     res:tuple[int,int] = (res_0,res_1)

#     return res


#print(ventana_estable([4, 6, 5, 9, 10, 8, 9, 7, 8, 8], 2) )


def ventana_estable(lecturas:list[int],umbral:int)->tuple[int,int]:

    long_mejor_ventana:int = 1
    res_0:int = 0
    res_1:int = 0

    for l in range(len(lecturas)):
        medicion_inicial:int = lecturas[l]
        
        long_actual:int = 0
        
        #si tengo que medicion_inicial = 10 y el umbral es 2 entonces las siguientes solo pueden estar entre 12 y 8
        maximo : int = medicion_inicial + umbral//2
        minimo : int = medicion_inicial - umbral//2

        for j in range(l,len(lecturas)):
            medicion_actual:int = lecturas[j]
            
            if (maximo >= medicion_actual) and (minimo <= medicion_actual):
                
                long_actual += 1

                if long_actual > long_mejor_ventana:
                    res_0 = l       
                    res_1 = j
                    long_mejor_ventana = long_actual    #si la longitud que vengo recorriendo es mejor que la que ya tengo, entonces actualizo la long de mi mejor ventana

            else:
                long_actual = 1

    res:tuple[int,int] = (res_0,res_1)

    return res


print(ventana_estable([1, 2, 3, 4, 5], 2))


assert ventana_estable([4, 6, 5, 9, 10, 8, 9, 7, 8, 8], 2) == (5, 9)
assert ventana_estable([3, 3, 1, 1, 1, 3], 0) == (2, 4)
#assert ventana_estable([1, 2, 3, 4, 5], 2) == (0, 2)   # empate: gana la primera
# assert ventana_estable([7], 0) == (0, 0)
# assert ventana_estable([5, -3, 4, -2, 0], 100) == (0, 4)
# assert ventana_estable([5, 3, 7], 2) == (0, 1)
# assert ventana_estable([0, 5, 0, 0], 1) == (2, 3)

