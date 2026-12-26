conj1 = {1, 2, 3, 4}
conj2 = {3, 4, 5, 6}
print("Primeiro conjunto:", conj1)
print("Segundo conjunto", conj2)
uniao = conj1.union(conj2)
intersec = conj1.intersection(conj2)
difer = conj1.difference(conj2)
print("Resultado da união:", uniao)
print("Resultado da intersecção:", intersec)
print("Resultado da diferença:", difer)

print("--------------------------------------------------------------------")

set1 = {"Carlos", 'Josiel', 'Jandira', 'Aline'}
set2 = {'Aline', 'Carlos', 'Jaqueline', 'Altair'}
intercc = set1.intersection(set2)
umgp = set1.symmetric_difference(set2)
todos = set1.union(set2)
print("Pessoas presentes nos dois grupos:", intercc)
print("Pessoas apenas em um grupo:", umgp)
print("Pessoas mencionadas:", todos)