# Programa que recebe alturas e calcula total

soma = 0 # valor final
qtde_entradas = 4 # contador

for i in range(qtde_entradas):
    altura = input("Entre com a altura: ")
    altura = float(altura)
    soma += altura

print("O total das alturas é: ", soma)