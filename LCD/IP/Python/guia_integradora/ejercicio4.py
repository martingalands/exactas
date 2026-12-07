# Ejercicio 4. Veterinaria - Tabla turnos
# Las personas responsables de los turnos est´an anotadas en una matriz donde las columnas representan los d´ıas, en orden de
# lunes a domingo, y cada fila un rango de una hora. Hay cuatro filas para los turnos de la ma˜nana (9, 10, 11 y 12 hs) y otras
# cuatro para la tarde (14, 15, 16 y 17).
# 1

# Para hacer más eficiente el trabajo del personal de una veterinaria, se necesita analizar si quienes quedan de responsables,
# están asignadas de manera continuada en los turnos de cada día.
# Para ello se pide desarrollar una funci´on en Python que, dada la matriz de turnos, devuelva una lista de tuplas de bool, una
# por cada d´ıa. Cada tupla debe contener dos elementos. El primer elemento debe ser True si y solo si todos los valores de los
# turnos de la ma˜nana para ese d´ıa son iguales entre s´ı. El segundo elemento debe ser True si y solo si todos los valores de los
# turnos de la tarde para ese d´ıa son iguales entre s´ı.
# Siempre hay una persona responsable en cualquier horario de la veterinaria.
# problema un responsable por turno (in grilla horaria : seq⟨seq⟨str⟩⟩) : seq⟨Bool × Bool⟩ {
# requiere: {|grilla horaria| = 8.}
# requiere: {Todos los elementos de grilla horaria tienen el mismo tama˜no (mayor a 0 y menor 8).}
# requiere: {No hay cadenas vac´ıas en las listas de grilla horaria.}
# asegura: {|res| = |grilla horaria[0]|.}
# asegura: {El primer valor de la tupla en res [i], con i:Z, 0 res| es igual a True los primeros 4 valores de la columna i de
# grilla horaria son iguales entre s´ı.}
# asegura: {El segundo valor de la tupla en res [i], con i:Z, 0 res| es igual a True los ´ultimos 4 valores de la columna i de
# grilla horaria son iguales entre s´ı.}
# }



#[[True,False,True,False,True,False,True],
# [True,False,True,False,True,True,True],
# [False,False,True,True,True,False,False],
# [True,False,True,False,True,True,True],
# [True,False,True,True,True,True,True],
# [True,True,True,True,True,True,True],
# [False,False,True,False,True,True,True],
# [False,True,True,False,True,False,True]]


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


#print(columna(mat,1))


#cuento la cantidad de columnas en grilla_horaria
#obtengo la columna j-esima
#recorro la columna j-esima, estableciendo el responsable inicial para el turno mañana (columna_actual[0]), el contador en 1 y un resultado provisorio, de momento False.
#si el elemento 1 coincide con el elemento 0 (el primero que puse) entonces aumento el contador en 1 y continuo
#si ya conté 4 iguales, entonces le pongo True al primer elemento de res_mañana, cambio el responsable_anterior por columna_actual[4] (el primero del TT) y reseteo el contador a 1
#si ya conté 4 iguales y estoy en el turno tarde (i>3), entonces pongo res_tarde = True
#al terminar con la columna le pongo res_mañana,res_tarde a res con un append.

def un_responsable_por_turno(grilla_horaria:list[list[str]])->list[tuple[bool,bool]]:
    
    #long_columna_grilla:int = len(columna(grilla_horaria,0))
    #dict_persona_contador:dict[str,tuple[bool,bool]] = {}

    res:list[tuple[bool,bool]] = []

    for j in range(len(grilla_horaria[0])):
        columna_actual:list[str] = columna(grilla_horaria,j)
        #print(columna_actual)
        contador = 1            #inicializo con 1 ya que comparo siempre contra el primero
        responsable_anterior:str = columna_actual[0]       #inicializo con el responsable que ya contabilicé
        res_mañana = False            #por ahora no tengo ningun caso True
        res_tarde = False
        i:int = 1
        while i in range(1,len(columna_actual)):
            #print(columna_actual[i])
            responsable_actual:str = columna_actual[i]
            if responsable_actual == responsable_anterior:

                contador += 1
                
                if contador == 4 and i<=3:
                    res_mañana = True
                    contador = 1
                    responsable_anterior = columna_actual[4]
                

                elif contador == 4 and i>3:
                    res_tarde = True

            
                    
            elif i < 3 and responsable_actual != responsable_anterior:
                i = 3
                contador = 0
                res_mañana = False
                responsable_anterior = columna_actual[4]

            elif i>3 and responsable_actual != responsable_anterior:
                res_tarde = False
                i = len(columna_actual)  #me salgo del while loop yendo al final de columna_actual (cuando haga i+=1 en la siguiente linea)
    
            
            #sea como sea aumento el contador. ya contemplé el caso de pasar turno tarde
            i += 1
        
        res.append((res_mañana,res_tarde))


    return res
                


print(un_responsable_por_turno(mat))