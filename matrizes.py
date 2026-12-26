mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("Penúltimo elemento da matriz:", mat[2][1])
print("Elementos da primeira linha:")
for elem in mat[0]:
    print(elem, end = ' ')
print()
print("Todos os elementos da matriz:")
for linha in mat:
    for elem in linha:
        print(elem, end = ' ')
print()

print("-----------------------------DESAFIO-----------------------------")

matriz = []
for i in range(3):
    linha = []
    for j in range(4):
        valor = int(input(f"Digite o valor para posição [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

# Inicializar maior e menor com o primeiro elemento
maior = matriz[0][0]
menor = matriz[0][0]
pos_maior = (0, 0)
pos_menor = (0, 0)

# Percorrer a matriz para encontrar maior e menor
for i in range(3):
    for j in range(4):
        if matriz[i][j] > maior:
            maior = matriz[i][j]
            pos_maior = (i, j)
        if matriz[i][j] < menor:
            menor = matriz[i][j]
            pos_menor = (i, j)

# Exibir resultados
print("\nMatriz preenchida:")
for linha in matriz:
    print(linha)

print(f"\nMaior elemento: {maior} na posição linha {pos_maior[0]} coluna {pos_maior[1]}")
print(f"Menor elemento: {menor} na posição linha {pos_menor[0]} coluna {pos_menor[1]}")
