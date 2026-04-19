#%%
print("Bem-vindo ao sistema que vende água!")
nome = input("Qual seu nome?")
print("Olá,", nome)

pergunta = """
Escolha sua água:
(1) Água natural
(2) Água com gás
""" 
valor_item = 0
opcao = input(pergunta)

if opcao == "1":
   valor_item = 2.50
elif opcao == "2":
   valor_item = 3.50

if valor_item == 0:
     print("Opção inválida")
else: 
   quantidade = int(input("Quantas garrafas?"))
   print(quantidade)
   valor_total = quantidade * valor_item
   print("O valor total é:", valor_total, "reais.")