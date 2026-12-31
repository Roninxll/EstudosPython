#Repetições

numero = int(input("Tabuada de qual número? "))

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
    

#Exercicio 1

for i in range(1,11):
    print(i)

#Exercicio 2 

numero = int(input('Me de um numero?'))

for i in range(1 , numero + 1):
    print(f'{numero} + {i} = { numero + i}')
    
    
# Exercicio 3 

numero = int(input('Me de um numero?'))

for n in range(1, 6):
    print(f'{numero} x {n} = {numero * n}')
    
# Exercicio 4

numero = int(input('Me de um numero?'))

for n in range(1, numero + 1):
    if n % 2 == 0:
        print(n)

     
        
        
