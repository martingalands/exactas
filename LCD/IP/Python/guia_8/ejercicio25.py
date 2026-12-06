#  Dado un archivo de texto y una frase, implementar una funci´on
# agregar frase al principio(in nombre archivo : str, in frase : str), que agregue la frase al comienzo del archivo original
# (similar al ejercicio anterior, sin hacer una copia del archivo).
# problema agregar frase al principio (in nombre archivo: seq⟨Char⟩, in frase: seq⟨Char⟩ ) {
# requiere: {nombre archivo es el path de un archivo existente y accesible}
# requiere: {frase no es vac´ıa}
# asegura: {frase se agrega como primera l´ınea del archivo nombre archivo, desplazando las anteriores hacia abajo}
# }
# Este problema no crea una copia del archivo de entrada, sino que lo modifica.

from io import TextIOWrapper



def agregar_frase_al_princio(nombre_archivo:str,frase:str):
    archivo: TextIOWrapper = open(nombre_archivo,"r")

    contenido:str = archivo.read()

    contenido = frase+'\n'+contenido

    archivo.close()

    archivo = open(nombre_archivo,"w")

    archivo.write(contenido)



agregar_frase_al_princio("guia_8/frase.txt","Juan camina lentamente hacia Rodrigo, con cautela.")