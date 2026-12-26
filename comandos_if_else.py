nota = float(input("Digite sua nota: "))
if nota >= 7.0:
    print("Aprovado(a)")
else:
    print("Reprovado(a)")

print("--------------------DESAFIO--------------------\n")
nome = str(input("Digite seu nome: "))
idade = int(input("Digite sua idade: "))
if idade >= 18:
    print(f"{nome}, você é maior de idade!")
else:
    print(f"{nome}, você é menor de idade")