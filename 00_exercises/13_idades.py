# Receber idades e utilizar métodos de lista

idades = []

while True: 
    
    idade = input("Insira a idade: ")
    if idade == "":
        break

    idades.append(int(idade))

media = sum(idades) / len(idades)
print("A média das idades é:", media)