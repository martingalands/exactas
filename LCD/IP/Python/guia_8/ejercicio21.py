


# Ejercicio 21. Implementar una soluci´on para el siguiente problema.
# problema la palabra mas frecuente (in nombre archivo: seq⟨Char⟩) : seq⟨Char⟩ {
# requiere: {nombre archivo es un archivo existente y accesible que tiene, por lo menos, una palabra}
# asegura: {res es una palabra que aparece en el archivo nombre archivo}
# asegura: {No hay ninguna palabra contenida en el archivo nombre archivo que aparezca m´as veces que la palabra res }
# }
# Para resolver el problema se aconseja utilizar un diccionario de palabras.


from io import TextIOWrapper

def separa_palabras(linea:str)->list[str]:
    res:list[str] = []
    palabra:str = ""

    for c in linea:
        if c == " ":
            res.append(palabra)
            palabra = ""
        elif c not in ["\n",".",",","?","#","}","{"]:
            palabra += c

    res.append(palabra)

    return res



#print(separa_palabras("hola, soy yo, martin\n"))

def la_palabra_mas_frecuente(nombre_archivo:str)->str:
    res:str = ""
    dict_palabras:dict[str,int] = {}

    archivo: TextIOWrapper = open(nombre_archivo,"r")

    contenido: str = archivo.readlines()

    for linea in contenido:
        lista_tokens : list[str] = separa_palabras(linea)
        #print(lista_tokens)

        for palabra in lista_tokens:
            if palabra in dict_palabras:
                dict_palabras[palabra] += 1
            else:
                dict_palabras[palabra] = 1

    #print(dict_palabras)
    res:str = ""
    cant_ocurrencias_palabra_cand:int = 0

    for palabra in dict_palabras:
        cantidad_ocurrencias:int = dict_palabras[palabra]
        
        if cantidad_ocurrencias > cant_ocurrencias_palabra_cand:
            
            cant_ocurrencias_palabra_cand = cantidad_ocurrencias
            res = palabra

    archivo.close()

    return res




    #voy agregando palabras al diccionario como clave.
    #si la palabra ya esta, sumo uno a su cantidad (valor del dict)
    #una vez finalizado, recorro el dict. utilizo una variable maxima_cantidad_de_aparicion y palabra que guarda la palabra de mayor cantidad de apariciones hasta el momento. si aparece otra piso ambas variables.



#ubicandome en una funcion "Shift" + Enter abre el interprete de python con esa funcion cargada



print(la_palabra_mas_frecuente("guia_8/frase.txt"))


