# Ejercicio 11. Sufijos que son pal´ındromos
# Decimos que una palabra es pal´ındromo si se lee igual de izquierda a derecha que de derecha a izquierda. Se nos pide programar
# en python la siguiente funci´on:
# problema cuantos sufijos son palindromos (in texto: str) : Z {
# requiere: {True}
# asegura: {res es igual a la cantidad de pal´ındromos que hay en el conjunto de sufijos de texto.}
# }
# Nota: un sufijo es una subsecuencia de texto que va desde una posici´on cualquiera hasta el al final de la palabra. Ej: ”Diego”,
# el conjunto de sufijos es: ”Diego”, ”iego”,”ego”,”go”, ”o”. Para este ejercicio no consideraremos a ”” como sufijo de ning´un texto.


#anana:

#anana -> len(sufijo )//2 = 2
# a == sufijo[5-1-0] = a
# n == sufijo[5-1-1] = n
# a == sufijo[5-1-2] = a
# n == sufijo[5-1-3] = n
# a == sufijo[5-1-4] = a

#nana -> len(sufijo)//2 = 2
#n == sufijo[4-1-0] = a

#es_palindromo = False 

#ana -> len(sufijo)//2
# a == sufijo[3-1-0] = a
# n == sufijo[3-1-1] = n
# a == sufijo[3-1-2] = a

#es_palindromo = True

#a ->len(sufijo)//2 = 1
# a == sufijo[1-1-0] = a

#es_palindromo = True


palabra = "ostentoso"


def cuantos_sufijos_son_palindromos(texto:str)->int:
    res: int = 0

    #agarro el i-esimo sufijo
    for i in range(len(texto)):

        sufijo:str = ""

        #ahora analizo si es palindromo o no

        #agarro la primera letra y la comparo con la ultima

        #armo el sufijo

        for j in range(i,len(texto)):           #tengo que armarme el sufijo porque no puedo hacer slicing
            sufijo = sufijo + texto[j]

        es_palindromo:bool = True

        for j in range(len(sufijo) // 2):           #no tiene que preocuparme que sea par o impar. La clave es que no necesitamos comparar el carácter del medio cuando la longitud es impar.
            if sufijo[j] != sufijo[len(sufijo) - 1 - j]:  #comparo contra el ultimo elemento en primer lugar, luego con el anteultimo, luego con el penultimo...
                es_palindromo = False

        if es_palindromo:
            res = res + 1


    return res


print(cuantos_sufijos_son_palindromos("anana"))

    