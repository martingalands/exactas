def es_primo(n:int)->bool:
    res:bool = True
    for i in range(2,n-1):
        if n%i == 0:
            res = False

    return res


#mat = [[1,2,3],[4,5,6],[7,8,9]]
#mat = [[4,6],[8,9]]
#mat = [[1]]
mat = [[1,2,8,7],[5,9,6,3],[1,4,7,2],[5,8,9,2]]

def ejercicio4(A:list[list[int]]):
    
    A_copia = A.copy()
    A.clear()

    for fila in range(len(A_copia)):
        A.append([])
        for columna in range(len(A_copia[0])):
            if es_primo(A_copia[fila][columna]):
                A[fila].append(0)
            else:
                A[fila].append(A_copia[fila][columna])


ejercicio4(mat)
print(mat)

