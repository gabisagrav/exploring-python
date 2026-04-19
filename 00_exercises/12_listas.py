# Programa que recebe lista de números
# e conta quantas vezes um numero especifico
# aparece na lista

#%%

lista = [1, 2, 3, 4, 3, 5, 4, 2, 1, 7, 4]
numero = int(input("Entre com um número"))

count = 0
for i in lista:
    if i == numero:
        count += 1 
        
print("O número", numero, "aparece", count, "vezes")

# %%  

# Solicite o usuário o número e exiba a contagem

lista = input("Escreva uma lista de números aleatórios e que estejam repetidos")
numero = input("Escolha um número")

count = 0
for i in lista:
    if i == numero:
        count +=1 

print("O número", numero, "aparece na lista", count, "vezes")