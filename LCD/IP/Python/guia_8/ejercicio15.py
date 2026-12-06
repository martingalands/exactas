#atencion a clientes(in c : Cola[tuple[str, int, bool, bool]]) → Cola[tuple[str, int, bool, bool]]

from queue import Queue as Cola


cola_prueba = Cola()

#(Nombre_Apellido,DNI,preferencial,prioridad)

#primero la gente con prioridad, luego la preferencial y por ultimo el resto

cola_prueba.put(("Juan Carlos",3892928,True,True))
cola_prueba.put(("Giancarlo Tucci",1861940,True,True))
cola_prueba.put(("Sandra Juan",7892928,True,False))
cola_prueba.put(("Martin Perez",2893925,False,False))
cola_prueba.put(("Carla Schwartz",2842920,False,False))
cola_prueba.put(("Carlos Salvatore",25698336,False, True))

def atencion_a_clientes(c:Cola[tuple[str,int,bool,bool]])->Cola[tuple[str,int,bool,bool]]:
    lista_preferencial: list[tuple[str,int,bool,bool]] = []
    lista_prioridad: list[tuple[str,int,bool,bool]] = []
    lista_restantes: list[tuple[str,int,bool,bool]] = []
    while not c.empty():
        cliente_actual: tuple[str,int,bool,bool] = c.get()
        preferencial: bool = cliente_actual[2]
        prioridad: bool = cliente_actual[3]
        if prioridad:
            lista_prioridad.append(cliente_actual)
        elif preferencial:
            lista_preferencial.append(cliente_actual)
        else:
            lista_restantes.append(cliente_actual)

    for cliente in lista_prioridad:
        c.put(cliente)

    for cliente in lista_preferencial:
        c.put(cliente)

    for cliente in lista_restantes:
        c.put(cliente)

    return c

final = atencion_a_clientes(cola_prueba)

while not final.empty():
    print(final.get())

