#Condicionais 
 
#Atividade 1
 
n = int(input('Me diga um numero:'))
 
if n % 2 == 0:
    print('par')
else:
    print('ímpar')
    
#Atividade 2

idade = int(input('Sua idade?'))

if idade >= 18: 
    print('Maior de idade')
else:
    print('Menor de idade')

#Atividade 3

peso = float(input('Qual o seu peso?'))
altura = float(input('Qual a sua altura?'))

imc = peso / (altura **2)

if imc < 18.5:
    print('Abaixo do peso')
elif 18.5 <= imc < 25:
    print('Peso normal')
else:
    print('Sobrepeso')

#Atividade 4

n1 = float(input('Nota 1:'))
n2 = float(input('Nota 2:'))
n3 = float(input('Nota 3:'))

media = (n1 + n2 + n3) / 3

if media >= 7.0:
    print(f'Média:{media:.2f} Aprovado')
elif media >= 5.0:
    print(f'Média:{media:.2f} Recuperação')
else:
    print(f'Média:{media:.2f} Reprovado')