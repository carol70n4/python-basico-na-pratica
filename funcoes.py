def encontra_maior(A, B):
    if A > B:
        return A
    else:
        return B
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
res = encontra_maior(num1, num2)
print("O maior número é:", res)
print("--------------------------------------------------------------------------")
def calcula_quadrado(lista):
    for elem in lista:
        quad = elem ** 2
        print(f"O quadrado de {elem} é {quad}")
lista_de_inteiros = [1, 2, 3, 4, 5]
calcula_quadrado(lista_de_inteiros)
print("--------------------------------------------------------------------------")
def soma(a, b): return a + b
def sub(a, b): return a - b
def mult(a, b): return a * b
def div(a, b): return "Erro" if b == 0 else a / b

while True:
    op = input("\n1-Soma 2-Sub 3-Mult 4-Div 0-Sair: ")
    if op == "0": break
    if op in "1234":
        a, b = map(float, input("Digite dois números: ").split())
        print("Resultado:", [soma, sub, mult, div][int(op)-1](a, b))
    else:
        print("Opção inválida")
