from io import TextIOWrapper

def contar_lineas(nombre_archivo:str)->int:
    archivo:TextIOWrapper = open(nombre_archivo,"r")             #binario
    contenido:str = archivo.readlines()
    res:int = len(contenido)

    return res



print(contar_lineas("guia_8/ejercicio27.py"))