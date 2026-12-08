#si el primer elemento de cada linea es un "#" entonces quito ese elemento y reescribo la linea. luego hago un writelines del archivo





from io import TextIOWrapper


def clonar_sin_comentarios(nombre_archivo_entrada:str,nombre_archivo_salida:str):
    archivo: TextIOWrapper = open(nombre_archivo_entrada,"r")
    contenido :str = archivo.readlines()

    linea_res:str = ""

    for linea in contenido:
        
        for c in range(len(linea)):
            caracter:str = linea[c]
            if caracter == "#" and c==0:
                linea = ""
            else:
                linea_res += caracter
        linea_res += "\n"

    archivo.close()

    archivo_salida: TextIOWrapper = open(nombre_archivo_salida,"w")
    archivo_salida.writelines(linea_res)

    archivo.close()



print(clonar_sin_comentarios("frase.txt","test.txt"))