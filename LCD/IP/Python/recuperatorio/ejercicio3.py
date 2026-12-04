"""Cada naipe tiene un valor numerico y un palo, representado por
una tupla (Z x seq<Char>) donde la primera componente es el valor y la segunda, el palo. Se guiere generar una nueva pila que contenga los mismos naipes que el mazo original, ubicando
en la parte superior (hacia el tope) los naipes de palo "rojo" y la parte inferior (hacia la base) los de palo "negro", manteniendoel orden relativo original entre los naipes
 del mismo palo.

problema generar_baraja_ordenada (in mazo: Pila(Z x
egtcharo. pilalz y sonlc

requiere: ( Para toda tupla t en mazo, 1 ≤ to ≤ 13 }
requiere: { Para toda tupla t en mazo, t1 = "rojo" o t1 = "negro
asegura: { tamano de res = tamano de mazo }
asegura: { Los elementos de res son exactamente una
ncuentran en posiciones inferiores (más cercanas al fondo)
que cualquier naipe d
que cualquier naipe de paciade naipes de palo "rojo" en res
asegura: ra shaciael tope) conserva el mismo orden relativo
ma cantidad de apariciones de sus elementos que tenian
en mazo}

asegura: Todos los naipes de palo negro en "res" se encuentran en posiciones de sus elementos que tenian
asegura: { La subsecuencia de naipes de palo "negro" en res desde el fondo hacia el tope) conserva el mismo orden relativo
y la misma cantidad de apariciones de sus elementos que tenían en mazo}

si el mazo original desde el fondo h
mazo: [(4, "rojo"), (10, "negro"),
0m5) (10, "negro"), (1, "rojo"), (7, "negro")i
La pila resultante de generar_baraja_ordenada(mazo) des
[(10, "negro"), (7, "negro"), (4, "rojo"),(1, "roiodesde el fondo hacia el tope debe ser:"""


from queue import LifoQueue as Pila

cola_prueba: Pila = Pila()

cola_prueba.put((6,"negro"))
cola_prueba.put((10,"rojo"))
cola_prueba.put((13,"rojo"))
cola_prueba.put((3,"negro"))
cola_prueba.put((12,"rojo"))
cola_prueba.put((1,"negro"))
cola_prueba.put((11,"negro"))
cola_prueba.put((2,"rojo"))
cola_prueba.put((7,"negro"))
cola_prueba.put((5,"negro"))
cola_prueba.put((1,"rojo"))



#rojos arriba
def generar_baraja_ordenada(mazo:Pila)->Pila:
    lista_palo_negro: list[tuple[int,str]]= []
    lista_palo_rojo: list[tuple[int,str]]= []
    
    while not mazo.empty():
        carta: tuple[int,str] = mazo.get()
        
        palo: str = carta[1]
        #numero: int = carta[1]
        if palo == "negro":
            lista_palo_negro.append(carta)
        else:
            lista_palo_rojo.append(carta)


    res: Pila = Pila()

    for carta in lista_palo_negro:
        res.put(carta)

    for carta in lista_palo_rojo:
        res.put(carta)

    return res


resultado = generar_baraja_ordenada(cola_prueba)

while not resultado.empty():
    print(resultado.get())
