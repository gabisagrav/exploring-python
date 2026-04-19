
nome = "Gabriella"
for taylor in nome: ## pode colocar qualquer coisa no lugar de taylor
    print(taylor)

#%% 

numero = 1
max_numero = 10

for i in range(1, max_numero+1): ## max numero +1 pq 100 - 1 é 99
    print(numero * i)

#%% 

for i in range(0, 100):
    if i % 4 == 0:
        print(i)

#%%

nome = input("qual seu nome?")
contador_a = 0

for letra in nome:
    if letra.lower() == "a":
        contador_a += 1

print("O nome", nome, "tem", contador_a, "letra A.")