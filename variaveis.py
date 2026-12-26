idade = 0
altura = 0.0
nome = ""

idade = int(input("Digite a sua idade: "))
altura = float(input("Digite a sua altura: "))
nome = input("Digite o seu nome: ")
print("Idade digitada:", idade)
print("Altura digitada:", altura)
print("Nome digitado:", nome)

print("--------------------DESAFIO!--------------------\n")
id = int(input("Digite sua identificação: "))
nome = str(input("Digite seu nome: "))
salário = float(input("Digite seu salário: "))
brasileiro = bool(int(input("Você é brasileiro? (1 para sim, 0 para não): ")))
print(f"Confira suas informações:\n")
print(f"Sua id é {id}, seu nome é {nome}, você ganha {salário} reais, sua nacionalidade é {brasileiro == 1}")