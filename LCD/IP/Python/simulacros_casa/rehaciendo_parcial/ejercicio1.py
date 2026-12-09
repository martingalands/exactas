# problema ejercicio1 (in s: seq⟨Z⟩) : Z x Z {
#   requiere: { Existen al menos dos posiciones i < j en rango tales que s[i] > s[j] }
#   asegura: { s[res0] > s[res1] }
#   asegura: { res0 < res1 }
#   asegura: { Sean i y j (con i < j) dos posiciones cualesquiera de s tales que s[i] > s[j], entonces res1 - res0 >= j - i }
# }

#res0,res1
#res1 > res 0
#devuelve una tupla que cumple que s[res0] > s[res1] y que es la que tiene a sus extremos res0 y res1 mas distantes entre si


# def ejercicio1(s:list[int])->tuple[int,int]:
#     #doble ciclo for porque tengo que ir moviendo toda la ventana

#     mejor_long : int = 1            #siempre la mejor_long va a ser 1, caso i == j
#     res_0:int = 0                   #si tengo un solo caso entonces res0,res1 deben ser 0
#     res_1:int = 0

#     for i in range(len(s)):
#         pos_final_cand :int = i     #aunque todo falle, tengo que cubrir i ==j

#         j:int = i+1                 #inmediatamente miro el siguiente a i
#         while j in range(i+1,len(s)) and s[i] > s[j]:       #aca tambien ingreso la condicion de arrancar con i+1

#             pos_final_cand = j      #corro el final de la ventana un poquito mas allá
#             j += 1                  #luego muevo j

        
#         long_actual:int = pos_final_cand - i + 1            #la longitud actual debe valer 1 si i == j, caso [2,3]
        
#         if long_actual > mejor_long:
#             res_0 = i
#             res_1 = pos_final_cand
#             mejor_long = long_actual

#     res:tuple[int,int] = (res_0,res_1)

#     return res

#print(ejercicio1([1,2,0,1,5,7,6,4,3,8]))
#print(ejercicio1([1]))
#print(ejercicio1([7,6,4,3,8]))
#print(ejercicio1([2,0,3]))
#print(ejercicio1([1,1,1,-1,1]))

#------------LA IMPLEMENTACION DE ARRIBA FUNCIONA---------------------


