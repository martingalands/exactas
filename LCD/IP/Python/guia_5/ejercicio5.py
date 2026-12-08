# Ejercicio 5. Implementar una soluci´on, que use pila, para el siguiente problema.

# problema esta bien balanceada (in s: seq⟨Char⟩) : Bool {
# requiere: {s solo puede tener n´umeros enteros, espacios y los s´ımbolos ’(’, ’)’, ’+’, ’-’, ’*’, ’/’}
# asegura: {res = true ↔ (La cantidad de par´entesis de apertura ’(´es igual a la de cierre ’)’) y (Para todo prefijo de ‘s‘, la
# cantidad de par´entesis de cierre no supera a la de apertura)}
# }
# Por cada par´entesis de cierre debe haber uno de apertura correspondiente antes de ´el. Las f´ormulas pueden tener:
# n´umeros enteros
# operaciones b´asicas +, −, ∗ y /
# par´entesis
# espacios
# Entonces las siguientes son f´ormulas aritm´eticas con sus par´entesis bien balanceados:
# 1 + ( 2 x 3 = ( 2 0 / 5 ) )
# 10 * ( 1 + ( 2 * ( =1)))
# Y la siguiente es una f´ormula que no tiene los par´entesis bien balanceados:
# 1 + ) 2 x 3 ( ( )


from queue import Queue as Pila


#secuencia: abro, abro , abro, abro, cierro, cierro, cierro, cierro. cuenta = 0
#secuencia2: abro,cierro,abro,cierro,abro,abro,cierro,cierro. cuenta = 0
#mala secuencia: abro, cierro, cierro. cuenta = -1
#mala secuencia 2: cierro, abro, abro, cierro. cuenta = 0 pero el orden esta mal


def esta_bien_balanceada(s:str)->bool:
    pila:Pila = Pila()
    cant_parentesis = 0
    for e in s:
        if e == "(":
            pila.put(e)
            cant_parentesis += 1 
        elif e== ")":
            pila.put(e)
            cant_parentesis += 1
            
    cuenta:int = 0
    i:int = cant_parentesis
    mal_formada :bool = False

    while not pila.empty():
        
        signo: str = pila.get()
        #print("Parentesis: ",signo)

        if (i == 0 and signo == "(" ) or (i == cant_parentesis and signo == ")"):           #aca habia un problema de orden. estaba entrando en los casos generales antes de ver esta condicion particular
            mal_formada = True
        elif signo == "(":
            cuenta += 1
        elif signo == ")":
            cuenta -= 1

        #print(cuenta,i,cant_parentesis)
        i -= 1
    
    res:bool = (cuenta == 0) and (not mal_formada)

    return res

print(esta_bien_balanceada("1 + ( 2 x 3 = ( 2 0 / 5 ) )"))
