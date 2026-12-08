# Ejercicio 14. Vamos a modelar una guardia de un hospital usando una cola donde se van almacenando los pedidos de atenci´on
# para los pacientes que van llegando. A cada paciente se le asigna una prioridad del 1 al 10 (donde la prioridad 1 es la m´as urgente
# y requiere atenci´on inmediata) junto con su nombre y la especialidad m´edica que le corresponde. Implementar una soluci´on para
# el siguiente problema.
# problema pacientes urgentes (in c:Cola[Z× seq⟨Char⟩ × seq⟨Char⟩]) : Z {
# requiere: {Todos los elementos de c tienen como primer componente de la tupla un entero positivo y menor a 11}
# asegura: {res es la cantidad de elementos de c que tienen como primer componente de la tupla un n´umero menor a 4}
# }


from queue import Queue as Cola

cola_prueba:Cola = Cola()

cola_prueba.put((1,"José","Dermatología"))
cola_prueba.put((5,"Matías","Dermatología"))
cola_prueba.put((3,"María","Neumonología"))
cola_prueba.put((2,"Juan","Traumalogía"))
cola_prueba.put((10,"Sandra","Psiquiatría"))

def pacientes_urgentes(c:Cola[tuple[int,str,str]])->int:
    res:int = 0
    while not c.empty():
        paciente:tuple[int,str,str] = c.get()
        urgencia:int = paciente[0]
        if urgencia < 4:
            res += 1

    return res


print(pacientes_urgentes(cola_prueba))

    