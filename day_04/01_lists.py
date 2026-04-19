## Listas

idades = [6, 13, 29, 31]
print(idades)

## Soma e média 

print(sum(idades) / len(idades))

## Soma e média com variáveis

media = sum(idades) / len(idades)
print(media)

# Média divisível por 02

media = sum(idades) / len(idades)
if media % 2 == 0:
    print("Sucesso")
else:
    print("Falha")

# Mínimo e máximo + manipulações

resultado = min(idades) + max(idades)
print(resultado)

## Listas de dados pessoas

gabriella = ["morena", 29, "mamãe"]
print(gabriella[1]) ## índice do elementro dentro da lista

#%%
# Lista dentro de lista

gatos = ["Chico", "Moleque", "Puma", "Filha", "Melvin", ["Morena", "Boris", "Cidinha"]]
print(gatos[5][1]) ## índice do elementro dentro da lista dentro da lista

outros_gatos = gatos[5]
gato_surdo = outros_gatos[1]
print(gato_surdo)

#%%
# Varias listas dentro de lista

gatos = ["Chico", "Moleque", "Puma", "Filha", "Melvin", 
["Nina", "Sandy", "Daphne", "Laurinha", "Chalita", "Serafim"], 
["Morena", "Boris", "Cidinha"]]

tamanho = len(gatos)
ult_pos = tamanho - 1 
print(gatos[ult_pos])

outros_gatos = gatos[ult_pos]
gato_surdo = outros_gatos[1]
print(gato_surdo)

gatos[ult_pos][len(outros_gatos) - 1]
gatos[-1][-1]

tamanho = len(gatos) 
primeiro = len(gatos) - tamanho
print(gatos[primeiro])
# QUE É IGUAL 
print(gatos[0])

print(gatos[0:3]) # range dentro da lista
print(gabriella[0:2])

#%%

# Dois últimos gatos da sogra

gatos = [["Chico", "Moleque", "Puma", "Filha", "Melvin"], 
["Nina", "Sandy", "Daphne", "Laurinha", "Chalita", "Serafim"], 
["Morena", "Boris", "Cidinha"]]

gatos_sogra = gatos[1] # Define quem é o conjunto de gatos da minha sogra
print(gatos_sogra)

tamanho_sogra = len(gatos_sogra) # Checa quantos elementos tem no conjunto gatos da sogra
print(tamanho_sogra)

ultimos_sogra = gatos_sogra[4:6] # Define quais elementros quero fatiar dentro do conjunto de gatos da sogra
print(ultimos_sogra)

# MAIS SIMPLES 

gatos[1][4:6]
gatos[1][-2:]

#%%

gatos = [["Chico", "Moleque", "Puma", "Filha", "Melvin"], 
["Nina", "Sandy", "Daphne", "Laurinha", "Chalita", "Serafim"], 
["Morena", "Boris", "Cidinha"]]

meus_gatos = gatos[0]
meus_gatos[::-1]

gatos[0][::-1]
gatos[::-1]
gatos[::2]

