# SAUDAÇÃO INICIAL
print("Bem-vindo ao sistema.")

# NOME
nome = input("Qual seu nome? ")
print("Oi,",nome, ". Que legal falar com você.")

# PERGUNTA
while True:

 pergunta = int(input("Quanto é 2+2? "))

 if pergunta == 4:
   print("Muito bem!")
   break
 else:
   print("Tente novamente!")

# IDADE

idade = input("E qual sua idade?")
dobro = idade * 2
print("Uau! Você sabia que o dobro da sua idade é:", dobro)