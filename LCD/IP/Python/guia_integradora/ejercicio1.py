# Ejercicio 1. Veterinaria - Stock
# En la veterinaria ”Exactas’s pets”, al finalizar cada día, el personal registra en papeles los nombres y la cantidad actual de
# los productos cuyo stock ha cambiado. Para mejorar la gestión, desde la dirección de la veterinaria han pedido desarrollar una
# solución en Python que les permita analizar las fluctuaciones del stock. Se pide implementar una función, que reciba una lista
# de tuplas donde cada tupla contiene el nombre de un producto y su stock en ese momento. La funci´on debe procesar esta lista
# y devolver un diccionario que tenga como clave el nombre del producto y como valor una tupla con su mínimo y máximo stock
# histórico registrado.

# problema stock productos (in stock cambios : seq⟨str × Z⟩) : seq⟨Z⟩ {
# requiere: {Todos los elementos de stock cambios están formados por un str no vacío y un entero ≥ 0.}
# asegura: {res tiene como claves solo los primeros elementos de las tuplas de stock cambios (o sea, un producto).}
# asegura: {res tiene como claves todos los primeros elementos de las tuplas de stock cambios.}
# asegura: {El valor en res de un producto es una tupla de cantidades. Su primer elemento es la menor cantidad de ese
# producto en stock cambios y como segundo valor el mayor.}
# }

#(str,int)
#[("A",5),("B",7),("C",5),("A",4),("B",2),("C",3),("D",2),("D",4),("A",55)]

#EN NINGUN LADO DICE QUE SON SOLO DOS REGISTROS EN STOCK CAMBIOS, PELOTUDO, LEE BIEN. PREGUNTAR TOODO ANTE CUALQUIER DUDA

def stock_productos(stock_cambios:list[tuple[str,int]])->dict[str,tuple[int,int]]:
    res:dict[str,tuple[int,int]] = {}
    dict_articulo_cantidad:dict[str,list[int]] = {}
    for registro in stock_cambios:
        producto = registro[0]
        cantidad = registro[1]
        #print(producto)
        if producto in dict_articulo_cantidad:
            print(dict_articulo_cantidad[producto])
            dict_articulo_cantidad[producto] += [cantidad]
        else:
            dict_articulo_cantidad[producto] = [cantidad]


    print(dict_articulo_cantidad)
    
    for articulo in dict_articulo_cantidad:
        lista_cantidades:list[int] = dict_articulo_cantidad[articulo]
        #print(articulo,lista_cantidades)
        minimo:int = busca_minimo(lista_cantidades)
        maximo:int = busca_maximo(lista_cantidades)
        res[articulo] = (minimo,maximo)


    return res




def busca_minimo(lista:list[int])->int:
    min:int = lista[0]
    for i in range(len(lista)):
        if lista[i] < min:
            min = lista[i]

    return min



def busca_maximo(lista:list[int])->int:
    maxi:int = lista[0]
    for i in range(len(lista)):
        if lista[i] > maxi:
            maxi = lista[i]

    return maxi



# print(busca_minimo([2,56,97,3,1]))

# print(busca_maximo([2,56,97,3,1]))




print(stock_productos([("A",5),("B",7),("C",5),("A",4),("B",2),("C",3),("D",2),("D",4),("A",55)]))
#




