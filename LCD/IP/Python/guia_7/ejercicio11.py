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


print(iguales_consecutivos([1,1,1]))
