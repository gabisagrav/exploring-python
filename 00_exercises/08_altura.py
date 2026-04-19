# Programa que recebe alturas e calcula total

soma = 0 # valor final

qtde_entradas = 4 # contador

while qtde_entradas > 0:
    altura = input("Entre com a altura: ")
    altura = float(altura)
    soma += altura
    qtde_entradas = qtde_entradas - 1

print("O total das alturas é: ", soma)