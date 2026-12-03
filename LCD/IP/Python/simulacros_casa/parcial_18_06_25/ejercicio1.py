#res es la cantidad de parejas s[i] y s[j] de números de s tales que s[i] + s[j] = n (con i < j) 

#cantidad_parejas_que_suman (in s: seq⟨Z⟩, in n: Z) : Z

def cantidad_de_parejas_que_suman(s:list[int],n:int):

    contador:int = 0
    for i in range(len(s)):
        for j in range(i,len(s)):
            if s[i]+s[j]==n:
                contador += 1

    return contador

print(cantidad_de_parejas_que_suman([1,3,2,5,4,8],5))


#agarro el i-esimo elemento
#a partir de ese i-esimo selecciono el j-esimo. si s[i]+s[j]==n entonces contador += 1
#si no nada.
#repito
#cuando llego al final continuo en i+1


        
#print(cantidad_parejas_que_suman([1,1], 2))
