#%%
print("Bem-vindo ao sistema que vende água!")
nome = input("Qual seu nome?")
print("Olá,", nome)

pergunta1 = """
Escolha sua água:
(1) Água natural
(2) Água com gás
""" 
total = 0
opcao = input(pergunta1)

if opcao == "1":
   total = 3
elif opcao == "2":
     total = 2

if opcao == "0":
    print("Opção inválida")
else:
    print("O total é:", total, "reais.")

print("Olá, bem vindo ao programa que vende água!")

pergunta = input("Qual água você gostaria de levar? Com gás ou sem gás?")
agua1 = "Com gás"
agua2 = "Sem gás"

if pergunta == agua1:
    print("Ficou R$3")
elif pergunta == agua2:
    print("Ficou R$2")
else:
    print("Opção inválida")