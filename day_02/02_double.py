# SAUDAÇÃO INICIAL
print("Bem-vindo ao sistema.")

# NOME
while True:

 nome = input("Qual seu nome? ")
 if nome.isalpha() or " " in nome:
    print("Oi,",nome, ". Que legal falar com você.")
    break
 else:
    print("Digite somente letras.")


# IDADE

idade = int(input("Qual sua idade?"))
dobro = idade * 2
print("Uau! Você sabia que o dobro da sua idade é:", dobro)

# PERGUNTA
while True:

 pergunta = int(input("Quanto é 2+2? "))

 if pergunta == 4:
   print("Muito bem!")
   break
 else:
   print("Tente novamente!")