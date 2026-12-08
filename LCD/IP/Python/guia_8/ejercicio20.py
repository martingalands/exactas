from io import TextIOWrapper


def separa_palabras(linea:str)->list[str]:
    res:list[str] = []
    palabra = ""
    for simbolo in linea:

        if simbolo == " ":
            res.append(palabra)
            palabra = ""
        elif simbolo not in ["\n","!","?","'","¿","¡",".",","] :
            palabra += simbolo

    res.append(palabra)

    return res

#print(separa_palabras("hola juancete, como estas?\n"))



def agrupar_por_longitud(nombre_archivo)->dict[int,int]:
    archivo:TextIOWrapper = open(nombre_archivo,"r")
    contenido:str = archivo.readlines()

    dict_longitud_palabra:dict[int,int] = {}

    for l in range(len(contenido)):
        tokens_linea:list[str] = separa_palabras(contenido[l])
        
        for palabra in tokens_linea:
            #print(palabra)
            longitud_palabra_actual:int = len(palabra)
            if longitud_palabra_actual not in dict_longitud_palabra:
                dict_longitud_palabra[longitud_palabra_actual] = 1
            else:
                dict_longitud_palabra[longitud_palabra_actual] += 1

    archivo.close()

    return dict_longitud_palabra


print(agrupar_por_longitud("guia_8/ejercicio27.py"))



