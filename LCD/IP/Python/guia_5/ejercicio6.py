# Ejercicio 6. La notaci´on polaca inversa, tambi´en conocida como notaci´on postfix, es una forma de escribir expresiones matem´aticas en la que los operadores siguen a sus operandos. Por ejemplo, la expresi´on “3 + 4” se escribe como “3 4 +” en notaci´on
# postfix. Para evaluar una expresi´on en notaci´on postfix, se puede usar una pila. Implementar una soluci´on para el siguiente
# problema.
# problema evaluar expresion (in s: seq⟨Char⟩) : R {
# requiere: {s solo contiene n´umeros enteros y los operadores binarios +, -, * y /}
# requiere: {Todos los elementos (operandos y operadores) est´an separados por un ´unico espacio}
# requiere: {La expresi´on es sint´acticamente v´alida: cada operador binario tiene exactamente dos operandos previos
# disponibles en el momento de su evaluaci´on.}
# asegura: {res es el valor obtenido al evaluar la expresi´on postfija representada por s}
# }
# Para resolver este problema, se recomienda seguir el siguiente algoritmo:
# 1. Dividir la expresi´on en tokens (operandos y operadores) utilizando espacios como delimitadores.
# 2. Recorre los tokens uno por uno.
# a) Si es un operando, agr´egalo a una pila.
# b) Si es un operador, saca los dos operandos superiores de la pila, apl´ıcale el operador y luego coloca el resultado en la
# pila.
# 3. Al final de la evaluaci´on, la pila contendr´a el resultado de la expresi´on.
# Ejemplo de uso:
# expresion = "3 4 + 5 * 2 -"
# resultado = evaluar_expresion(expresion)
# print(resultado) # Deber´ıa imprimir 33



# problema evaluar expresion (in s: seq⟨Char⟩) : R {
# requiere: {s solo contiene n´umeros enteros y los operadores binarios +, -, * y /}
# requiere: {Todos los elementos (operandos y operadores) est´an separados por un ´unico espacio}
# requiere: {La expresi´on es sint´acticamente v´alida: cada operador binario tiene exactamente dos operandos previos
# disponibles en el momento de su evaluaci´on.}
# asegura: {res es el valor obtenido al evaluar la expresi´on postfija representada por s}
# }

#primero tokenizo, obtengo una lista con todos los operandos y operadores
#luego recorro toda la lista separando operandos de operadores
#si tengo un operando, lo agrego a la pila de operandos
#si tengo un operador, opero con lo que ya puse en la lista.
#cuando termino de operar, guardo el resultado en pila_operandos
#si siguen habiendo operaciones, traigo el 


from queue import LifoQueue as Pila

def evaluar_expresion(s:str)->float:
    pila_operandos :Pila = Pila()
    tokens:list[str] = tokeniza(s)
    res:float = None

    for token in tokens:
        if token in ["+","-","*","/"]:
            
            resultado_parcial:float = None          #no defino resultado parcial, aun
            operandos:list[int] = []                #meto los operandos en una lista, entran al reves por el desencolado

            while not pila_operandos.empty():       #desencolo
                operando = pila_operandos.get()
                operandos.insert(0,float(operando)) #transformo a float una sola vez
            
            for operando in operandos:
                if token == "+":
                    if resultado_parcial is not None:   #meto la condicion para no tener problemas de tipo
                        resultado_parcial += operando   
                    else:
                        resultado_parcial = operando
                elif token == "-":
                    if resultado_parcial is not None:
                        resultado_parcial -= operando
                    else:
                        resultado_parcial = operando
                elif token == "*":
                    if resultado_parcial is not None:
                        resultado_parcial *= operando
                    else:
                        resultado_parcial = operando
                elif token == "/":
                    if resultado_parcial is not None:
                        resultado_parcial /= operando
                    else:
                        resultado_parcial = operando
            
            
            pila_operandos.put(resultado_parcial)       #apilo los resultados parciales

        else:
            pila_operandos.put(token)                   #si el token no es un operador, es un operando
            #print(token)

    res = pila_operandos.get()                          #res es un float, resultado de lo que quedó en la pila_operandos

    return res


def tokeniza(s:str)->list[str]:
    lista:list[str] = []
    for elem in s:
        if elem != " ":
            lista.append(elem)
    return lista

#print(tokeniza("hola como estas"))
print(evaluar_expresion("5 2 -"))

#print(tokeniza("3 4 + 5 * 2 -"))
