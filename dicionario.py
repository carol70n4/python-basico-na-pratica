'''pessoa = {
    "nome": 'teste',
    "peso": 0.0,
    "idade": 0
}
print("Dados da pessoa: ")
print("Nome:", pessoa['nome'])
print("Peso:", pessoa['peso'])
print("Idade:", pessoa['idade'])
print()
pessoa['nome'] = 'Texto'
pessoa['peso'] = 99.99
pessoa['idade'] = 10
print("Dados da pessoa: ")
print("Nome:", pessoa['nome'])
print("Peso:", pessoa['peso'])
print("Idade:", pessoa['idade'])
print()
pessoa["nome"] = input("Digite seu nome: ")
pessoa["peso"] = float(input("Digite seu peso: "))
pessoa["idade"] = int(input("Digite sua idade: "))
print("Dados da pessoa: ")
print("Nome:", pessoa['nome'])
print("Peso:", pessoa['peso'])
print("Idade:", pessoa['idade'])
print()'''
print("--------------------------------------------------------------------")
lista_pessoas = []
for _ in range(3):
    pessoa = {}
    pessoa["nome"] = input("Digite seu nome: ")
    pessoa["peso"] = float(input("Digite seu peso: "))
    pessoa["idade"] = int(input("Digite sua idade: "))
    lista_pessoas.append(pessoa)
print("\nDados das pessoas:")
for pessoa in lista_pessoas:
    print("Nome:", pessoa['nome'])
    print("Peso:", pessoa['peso'])
    print("Idade:", pessoa['idade'])
print("--------------------------------------------------------------------")
# Programa para cadastrar até 5 produtos em um dicionário
produtos = {}  # dicionário vazio
for i in range(5):
    print(f"\nCadastro do produto {i+1}:")
    id_produto = input("Digite o ID do produto: ")
    nome = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço do produto: "))
    # Armazena os dados no dicionário
    produtos[id_produto] = {"nome": nome, "preço": preco}
    # Exibe quantidade cadastrada e lista de produtos
    print(f"\nQuantidade de produtos cadastrados: {len(produtos)}")
    print("Produtos cadastrados:")
    for id_p, dados in produtos.items():
        print(f"ID: {id_p} | Nome: {dados['nome']} | Preço: R$ {dados['preço']:.2f}")