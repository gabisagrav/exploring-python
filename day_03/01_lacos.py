# Tabuada

numero = 7
count = 1  

while count <= 10:
    print(numero, "x", count, "=", numero * count)
    count += 1

print("Isso é tudo, pessoal")

#%%

# números divisíveis por 4

count = 4

while count <= 100:
    resto = count % 4 
    if resto == 0:
        print(count) 
        
    count += 1
