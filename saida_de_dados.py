print(f"O valor inteiro em decimal é: {10:d}")
print(f"O valor inteiro em binário é: {10:b}")
print(f"O valor de Pi é: {3.14159265: f}")
print(f"O valor de Pi é: {3.14159265: .2f}")

num = 123456789.0
# Formatação científica padrão (6 casas decimais)
print(f"{num:e}") 
# Formatação com 2 casas decimais (mais comum)
print(f"{num:.2e}") 
# Usando E maiúsculo
print(f"{num:.2E}") 

texto = "Maria"
# Largura 10, alinhado à esquerda
print(f"{texto:<10}")
# Largura 10, alinhado à direita
print(f"{texto:>10}")
# Largura 10, centralizado
print(f"{texto:^10}")
# Largura 10, preenchendo com '#'
print(f"{texto:#<10}")
print(f"{texto:.2}")

from datetime import datetime
agora = datetime.now()
print(agora.strftime("%d/%m/%Y %H:%M"))
print(agora.strftime("%H:%M:%S"))

print("\toi")
print("\voi")

print("\n--------------------DESAFIO!--------------------")
nome = 'Maria'
idade = 20
salário = 50.200
nacionalidade = 'brasileira'
print(f"Meu nome é {nome}, tenho {idade} anos, ganho {salário:.2f} por hora, e sou {nacionalidade}")