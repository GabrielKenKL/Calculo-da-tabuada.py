#Receba um número. Calcule e mostre os resultados da tabuada desse número.

#Algoritmo tabuada
#declarar
N = 0
resultado = 0

#início
N = float(input("Digite o número a ser realizado a tabuada: "))
for i in range(1, 11):
    resultado = i * N
    print(N , "x" , i , "=" , resultado)