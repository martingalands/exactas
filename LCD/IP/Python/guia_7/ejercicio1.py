# def pertenece (s:list,e:int)->bool:
#     res: bool = e in s
#     return res

def pertenece(s:list,e:int)->bool:
    for i in s:
        if e==i:
            return True

#print(pertenece([1,2,3],1))


def divide_a_todos (s:list,e:int)->bool:
    res = True
    for i in s:
        if i % e == 0:
            return True
        else:
            return False


#print(divide_a_todos([2,4,6],2))


def suma_total (s:list)->int:
    res : int = 0 
    for i in range(len(s)):
        res += s[i]
    return res

#print(suma_total([1,2,3]))


def maximo(s:list)->int:
    m : int = 0
    for i in s:
        if i > m:
            m = i
        else:
            pass
    return m

#print(maximo([1,42,3]))



def minimo(s:list)->int:
    m : int = 0
    for i in s:
        if i < m:
            m = i
        else:
            pass
    return m

#print(minimo([-45,0,3]))



def pos_maximo(s:list)->int:
    if len(s)==0:
        return -1
    else:
        pm: int = 0
        mx: int = maximo(s)
        for i in range(len(s)):
            if s[i]>=mx:
                pm = i
            else:
                pass
        return pm

#print(pos_maximo([2,5,89,0,-1]))


def pos_minimo(s:list)->int:
    if len(s)==0:
        return -1
    else:
        pm: int = 0
        mx: int = minimo(s)
        for i in range(len(s)):
            if s[i]>=mx:
                pm = i
            else:
                pass
        return pm


#print(pos_minimo([2,-1,89,0,-1]))




def ordenados(s:list)->bool:
    res: bool = True
    for i in range(len(s)-1):
        if s[i]<s[i+1]:
            res = True and res
        else:
            res = False and res

    return res

#print(ordenados([1,5,3]))

def long_mayorASiete(s:list)->bool:
    res: bool = True
    for i in s:
        if len(i)>7:
            res = True and res
        else:
            res = False and res

    return res


#print(long_mayorASiete(["octagenario","octagenario","octagenario","octagenario"]))


# def es_palindroma(s:str)->bool:
#     if s == [] or len(s)==1:
#         return True
#     else:
#         res : bool = True
#         for i in range(len(s)):
#             if s[i]==s[-1-i]:    <---- no permitido
#                 res = True and res
#             else:
#                 return False
#         return True


def es_palindroma(s: str) -> bool:
    i: int = 0
    j: int = len(s) - 1

    while i < j:
        if s[i] != s[j]:    #<--- en cada paso muevo el borde derecho hacia el centro.
            return False      #corto la funcion en cuanto no se da la condicion de palindromidad
        i = i + 1             #avanzo en i
        j = j - 1             #retrocedo en j

    return True

# print(es_palindroma("neuquen"))
# print(es_palindroma("menem"))
# print(es_palindroma("dios"))
# print(es_palindroma("anitalavalatina"))



# 11. Recorrer una seq⟨Z⟩ y devolver verdadero si hay 3 n´umeros iguales consecutivos, en cualquier posici´on y False en caso
# contrario.
# problema iguales consecutivos (in s:seq⟨Z⟩) : Bool {
# requiere: { T rue }
# asegura: { (res = true) ↔ (existe i, j, k ∈ Z tal que (0 ≤ i, j, k < (|s| − 1)) y (i + 2 = j + 1 = k) y
# (s[i] = s[j] = s[k])) }
# }

#agarro el primer numero de la lista
#inicializo res como False
#recorro a partir del primero
#si el segundo es igual al primero entonces 

#inicializo res como False y contador = 0
#agarro el i-esimo numero de la lista
#recorro a partir del siguiente al i-esimo (j-esimo) y contador = 1
#si el j-esimo es igual al i-esimo entonces res = res or True y contador = 2
#si el k-esimo es igual al j-esimo entonces res = res or True y contador = 3

#i-esimo = s[i]
#j-esimo = s[j]
#k-esimo = s[k]

#si no encontro 3 iguales entonces contador = 1 y res = res and False
#si 
#si s[i] == s[i+1] == s[i+2] entonces res = res or True


#si contador = 3 entonces return res

def iguales_consecutivos(s:list[int])->bool:
    res:bool = False

    contador = 0

    for i in range(len(s)-3):
        if s[i] == s[i+1] == s[i+2]:
            res = res or True
    return res


#print(iguales_consecutivos([1,1,1]))




# 14. Cantidad de d´ıgitos impares.
# problema cantidad digitos impares (in s:seq⟨Z⟩) : Z {
# requiere: { Todos los elementos de n´umeros son mayores o iguales a 0 }
# asegura: { res es la cantidad total de d´ıgitos impares que aparecen en cada uno de los elementos de n´umeros }
# }
# Por ejemplo, si la lista de n´umeros es [57, 2383, 812, 246], entonces el resultado esperado ser´ıa 5 (los d´ıgitos impares
# son 5, 7, 3, 3 y 1).



#agarro el primer elemento, veo todos sus digitos. si alguno es impar, sumo 1 al contador
#hago una funcion que separe los digitos para cada elemento

def separa_digitos(n:int)->list[int]:
    res:list[int] = []
    while not n < 10:
        resto = n % 10
        n = n // 10
        res.insert(0,resto)
    res.insert(0,n)

    return res

#print(separa_digitos(123562))

#la operacion // da division entera y haciendo por 10, avanza al siguiente digito
# la operacion % sirve para buscar el resto, que es lo que tengo que poner en la lista

def cantidad_digitos_impares(s:list[int])->int:
    contador:int = 0
    for elem in s:
        digitos:list[int] = separa_digitos(elem)
        for d in digitos:
            if d % 2 != 0:
                contador += 1

    return contador



print(cantidad_digitos_impares([57, 2383, 812, 246]))
