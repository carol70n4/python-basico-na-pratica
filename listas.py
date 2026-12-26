'''v = []
s = 0
for i in range(5):
    dado = int(input("Digite um número inteiro: "))
    v.append(dado)
    s += dado
media = s/5
for elem in v:
    print(elem, end = ' ')
print(f"\nMédia dos elementos: {media}")'''

v = []

while True:
    dado = int(input("Digite um número inteiro (0 para parar): "))
    if dado == 0:
        break
    v.append(dado)
print("Quantidade de elementos:", len(v))
print("Menor número:", min(v))
print("Maior número:", max(v))