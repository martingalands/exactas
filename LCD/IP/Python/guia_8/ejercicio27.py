# Implementar una soluci´on para el siguiente problema.
# problema calcular promedio por estudiante (in nombre archivo notas: seq⟨Char⟩, in nombre archivo promedios: seq⟨Char⟩)
# {
# requiere: {nombre archivo notas es el path de un archivo existente y accesible, con formato CSV: cada l´ınea tendr´a
# n´umero de LU, materia, fecha y nota, todo separado por comas}
# requiere: {nombre archivo promedios es el path de un archivo distinto, accesible para escritura}
# asegura: {El archivo nombre archivo promedios contiene una l´ınea por estudiante del archivo nombre archivo notas,
# con su LU y su promedio separados por una coma}
# }
# El contenido del archivo nombre archivo notas tiene el siguiente formato:
# nro de LU ( str ) , materia ( str ) , fecha ( str ) , nota ( float )
# Analizar el problema y modularizar el c´odigo apropiadamente. Una opci´on es implementar una funci´on auxiliar que cumpla
# la siguiente especificaci´on.
# problema promedio estudiante (in notas de estudiantes: seq⟨seq⟨Char⟩⟩, in lu: seq⟨Char⟩ ) : R {
# requiere: {notas de estudiantes tiene el contenido del archivo de notas. Cada elemento de la lista es una l´ınea de ese
# archivo, con formato CSV: tendr´a n´umero de LU, materia, fecha y nota, todo separado por comas}
# requiere: {lu corresponde a una LU presente en notas de estudiantes}
# asegura: {res es el promedio de las notas asociadas a lu en notas de estudiantes}
# }


from io import TextIOWrapper  #anotacion de tipo de dato de texto IO


def calcula_promedio(lista_notas:list[float])->float:
    suma: float = 0
    long: int = len(lista_notas)
    for nota in lista_notas:
        suma += nota
    return suma/long
    

#print(calcula_promedio([10,2,5,7,9.1]))


def calcular_promedio_por_estudiante(nombre_archivo_notas:str,nombre_archivo_promedios:str):
    archivo:TextIOWrapper = open(nombre_archivo_notas,"r")
    lista_examenes = list[tuple[str,str,str,float]]
    dict_notas_alumno:dict[str,list[float]] = {}

    for linea in archivo:   #automaticamente se reconoce el salto de linea

        contenido:list[str] = linea.strip('\n')   #como estoy leyendo bytes tengo que sacar el salto de linea

        lista_contenido:list[str] = contenido.split(',')   #separo el contenido en una lista. creo que split no se puede, pero se resuelve con un for y haciendo un append para cada linea en una linea:list[str]

        libreta:str = lista_contenido[0]

        nota:float = float(lista_contenido[3])

        
        if libreta not in dict_notas_alumno:
            dict_notas_alumno[libreta] = [nota]
        else:
            dict_notas_alumno[libreta].append(nota)

    archivo.close()   #siempre debo cerrar los archivos que abrí


    archivo_salida:TextIOWrapper = open(nombre_archivo_promedios,"w")  #abro en modo escritura

    for clave in dict_notas_alumno:
        archivo_salida.write(clave+','+str(calcula_promedio(dict_notas_alumno[clave]))+'\n')   #concateno todo como texto

    archivo_salida.close()



calcular_promedio_por_estudiante("/home/martingalan/Documentos/GitHub/exactas/LCD/IP/Python/guia_8/notas.txt","/home/martingalan/Documentos/GitHub/exactas/LCD/IP/Python/guia_8/prom_calc.txt")
