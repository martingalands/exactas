import numpy as np
from ejercicio3 import *

# 7. Opcional: Implementar una funci´on que tome un entero d y otro p y eleve una matriz cuadrada de tama˜no d con
# valores generados al azar a la potencia p. Es decir, multiplique a la matriz generada al azar por s´ı misma p veces.
# Realizar experimentos con diferentes valores de d. ¿Qu´e pasa con valores muy grandes?
# problema exponenciacion matriz (in d:Z, in p:Z) : seq⟨seq⟨Z⟩⟩ {
# requiere: { d, p ∈ Z y d, p > 0 }
# asegura: { esM atriz(m) y |columna(m, 0)| = d y |columna(transponer(m), 0)| = d y res =
# Qp
# i=1 m }
# }
# Nota 1: record´a que en la multiplicaci´on de una matriz cuadrada de dimensi´on d por si misma cada posici´on se calcula
# como res[i][j] = Pd−1
# k=0(m[i][k] × m[k][j])


def exponenciacion_matriz(d:int,p:int)->list[list[int]]:
    m:list[list[int]] = np.random.random((d, d))
    res:list[list[int]] = multiplica(m)
    return res


def multiplica(m:list[list[int]]):
    res :list[list[int]] = []
    m_t: list[list[int]] = trasponer(m)
    for fila in range(len(m)):
        fila_res:list[int] = []
        for columna in range(len(m[0])):
            fila_res.append( m[fila][columna] * m_t[fila][columna])
        res.append(fila_res)

    return res

# print(multiplica([[2,0],
#                   [0,2]]))

test = exponenciacion_matriz(5,2)

print(test,len(test))
#print(multiplica([[0,0],[0,0]]))
#print(multiplica([[1,0],[0,1]]))
#print(multiplica([[1/2,0],[0,1]]))