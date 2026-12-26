tupla = (0, 1, 3, 3, 5, 7, 7, 7)
print("Conteúdo da tupla: ", tupla)
qtde_elems = len(tupla)
print("Quantidade de elementos na tupla:", qtde_elems)
qtde_setes = tupla.count(7)
print("Quantidade de elementos iguais a 7:", qtde_setes)
elem_pos_4 = tupla[4]
print("Elementos da posição 4:", elem_pos_4)

# Criando a tupla com as frutas
frutas = ("maçã", "banana", "laranja")
# Imprimindo cada fruta com um loop for
print("Frutas disponíveis na quitanda:")
for fruta in frutas:
    print(fruta)
# Mostrando a quantidade de elementos na tupla
print("\nQuantidade de elementos na tupla:", len(frutas))