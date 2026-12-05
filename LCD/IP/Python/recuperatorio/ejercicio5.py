#agarro el primer elemento del diccionario de la red.
#miro el origen de la tupla actual. si coincide on lo que busco entonces me fijo si coincide tambien el destino.
#si coincide anoto en una variable "mejor_tiempo" el tiempo que toma
#si no coincide busco en el resto de la red.
#como se puede combinar, entonces agrego una nueva variable combina_con
#


#--------------------MI VERSION--------------------------


# def viaje_mas_rapido(red:dict[str,tuple[str,str,int]],origen:str,destino:str):
#     mejor_tiempo:int = 0
#     #combinacion_en:str = ""
#     for transp in red:
#         transp_actual:list[tuple[str,str,int]] = red[transp]
        
#         for recorrido in range(len(transp_actual)):
            
#             origen_recorr = transp_actual[recorrido][0]
#             destino_recorr = transp_actual[recorrido][1]
#             tiempo_recorr = transp_actual[recorrido][2]

#             #busca tiempo optimo
#             if origen == origen_recorr and destino == destino_recorr:
#                 if tiempo_recorr <= mejor_tiempo or mejor_tiempo == 0:  #agrego salvedad de que estoy recorriendo por primera vez
#                     mejor_tiempo = tiempo_recorr
                
#             elif origen_recorr == origen and not destino == destino_recorr:
#                 #combinacion_en:str = destino_recorr
                
#                 #idea: recursiono para buscar en toda la lista nuevamente para hallar el mejor tiempo que una el lugar de combinacion con el destino final y sumo finalmente
#                 mejor_tiempo = viaje_mas_rapido(red,destino_recorr,destino)+tiempo_recorr



#     return mejor_tiempo


#Ok!
#ES UNA BUENA IMPLEMENTACION PERO FALLA CON QUEDARSE EN ALGUNOS CASOS CON LA MEJOR COMBINACION. VER TESTS
#SI LO PENSABA UN POCO MAS, SEPARANDO EN CASOS SALIA PERFECTO


##---------------------VERSION DE CHATGPT-----------------------


#ESTA VERSION SEPARA RECORRIDO DIRECTO Y RECORRIDO CON COMBINACION. SE RENOMBRA RECORRIDO A PRIMER TRAMO PARA 
#CONSIDERAR CASO CON COMBINACION
#SI NO SE LLEGA A DESTINO SE PASA AL ELSE Y SE BUSCA EN TODA LA RED EL SEGUNDO TRAMO Y DESTINO.
#EN ESE ULTIMO CASO EL TIEMPO ES LA SUMA DE TRAMO 1  Y TRAMO 2

def viaje_mas_rapido(red: dict, origen: str, destino: str):

    mejor_tiempo = None

    for transp in red:
        for recorrido in range(len(red[transp])):

            primer_tramo = red[transp][recorrido]

            if primer_tramo[0] == origen:

                # Caso 1: viaje directo
                if primer_tramo[1] == destino:
                    if mejor_tiempo is None or primer_tramo[2] < mejor_tiempo:
                        mejor_tiempo = primer_tramo[2]

                # Caso 2: buscar una combinación
                else:
                    for transp2 in red:
                        for recorrido2 in range(len(red[transp2])):

                            segundo_tramo = red[transp2][recorrido2]

                            if segundo_tramo[0] == primer_tramo[1] and segundo_tramo[1] == destino:

                                tiempo_total = primer_tramo[2] + segundo_tramo[2]

                                if mejor_tiempo is None or tiempo_total < mejor_tiempo:
                                    mejor_tiempo = tiempo_total

    return mejor_tiempo




# red = {"colectivo":[("Obelisco","Constitucion",27),("Obelisco","Estación La Plata",93),("Palermo","Obelisco",30)],"tren":[("Constitucion","Estación La Plata",47),("Constitucion","Lomas de Zamora",30)],"subte":[("Palermo","Obelisco",20),("Obelisco","Constitucion",15)]}


# print(viaje_mas_rapido(red,"Obelisco","Lomas de Zamora"))

# red1 = {
#     "colectivo": [
#         ("A", "B", 20)
#     ]
# }

# print(viaje_mas_rapido(red1, "A", "B"))
# # Esperado: 20


# red2 = {
#     "colectivo": [
#         ("A", "B", 30),
#         ("A", "B", 15)
#     ],
#     "tren": [
#         ("A", "B", 25)
#     ]
# }

# print(viaje_mas_rapido(red2, "A", "B"))
# # Esperado: 15


# red3 = {
#     "colectivo": [
#         ("A", "B", 20)
#     ],
#     "tren": [
#         ("B", "C", 30)
#     ]
# }

# print(viaje_mas_rapido(red3, "A", "C"))
# # Esperado: 50

# red4 = {
#     "colectivo": [
#         ("A", "C", 60),
#         ("A", "B", 15)
#     ],
#     "tren": [
#         ("B", "C", 20)
#     ]
# }

# print(viaje_mas_rapido(red4, "A", "C"))
# # Esperado: 35


red5 = {
    "colectivo": [
        ("A", "B", 10),
        ("A", "D", 30)
    ],
    "tren": [
        ("B", "C", 20),
        ("D", "C", 5)
    ]
}

print(viaje_mas_rapido(red5, "A", "C"))
# Esperado: 25

# red6 = {
#     "colectivo": [
#         ("A", "B", 10)
#     ],
#     "tren": [
#         ("C", "D", 20)
#     ]
# }

# print(viaje_mas_rapido(red6, "A", "D"))
# # Esperado: None


# red8 = {
#     "colectivo": [
#         ("A", "C", 100),
#         ("A", "B", 5)
#     ],
#     "tren": [
#         ("B", "C", 5)
#     ]
# }

# print(viaje_mas_rapido(red8, "A", "C"))
# # Esperado: 10

