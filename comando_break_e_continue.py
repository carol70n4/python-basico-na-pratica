'''for i in range(1, 11):
    if i == 5:
        continue
    print(i, end = ' ')

for i in range(1, 11):
    if i == 5:
        break
    print(i, end = ' ')'''

print("--------------------DESAFIO!--------------------")
cont = 0
for num in range(1,999):
    num = int(input("Digite 0 para encerrar o programa e 1 para incrementar ao contador: "))
    if num == 1:
        cont += 1
        continue
    elif num == 0:
        break