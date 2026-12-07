mat = [
    ["Carlos","Juana","Ramiro","Juana","Carlos","Juana","Carlos"],
    ["Carlos","Juana","Carlos","Juana","Carlos","Carlos","Carlos"],
    ["Carlos","Juana","Carlos","Carlos","Carlos","Juana","Juana"],
    ["Carlos","Juana","Ramiro","Juana","Ramiro","Ramiro","Ramiro"],
    ["Juana","Juana","Carlos","Carlos","Carlos","Carlos","Ramiro"],
    ["Juana","Carlos","Carlos","Carlos","Carlos","Ramiro","Ramiro"],
    ["Juana","Juana","Ramiro","Carlos","Carlos","Carlos","Ramiro"],
    ["Juana","Carlos","Carlos","Juana","Carlos","Juana","Ramiro"]
]


#tengo que ver si los primeros 4 elementos son iguales y si los ultimos 4 elementos son iguales
#uso una funcion para obtener la columna y chequear por dia


def columna(grilla_horaria:list[list[str]],c:int)->list[str]:
    res_columna : list[str] = []
    for fila in grilla_horaria:
        for i in range(len(fila)):
            if c==i:
                res_columna.append(fila[i])
    return res_columna



def un_responsable_por_turno(grilla_horaria:list[list[str]])->list[tuple[bool,bool]]:
    res : list[tuple[bool,bool]] = []

    contador =  1
    #cuantas columnas hay? tengo que recorrer cada una
    for j in range(len(grilla_horaria)-1):

        #obtengo la j-esima columna
        columna_actual = columna(grilla_horaria,j)

        print(columna_actual)

        #defino el primer responsable en responsable_anterior para poder comparar
        responsable_anterior = columna_actual[0]

        res_mañana:bool = False
        res_tarde:bool = False

        #barro todos los elementos de la columna

        for r in range(1,len(columna_actual)):
            responsable_actual:str = columna_actual[r]

            #separo en 3 casos:

            #coincide y estoy en turno mañana
            if responsable_anterior == responsable_actual and r<4:
                contador += 1

                if contador == 4 and r==3:
                    res_mañana = True
                    contador = 1
                    responsable_anterior = columna_actual[r]

            #estoy en turno tarde (justo en el cambio). tengo que marcar el reseteo
            elif r==4:
                responsable_anterior = responsable_actual
                contador = 1

            #coincide y estoy en turno tarde
            elif responsable_anterior == responsable_actual and r>4:
                    
                    contador += 1
                    if contador == 4 and r==7:
                        res_tarde = True
                        contador = 1


        res.append((res_mañana,res_tarde))



    return res

            
print(un_responsable_por_turno(mat))

    
    