from binary_search.binary_search import BinarySearch

# Criar uma instância com a lista ordenada
bs = BinarySearch(sorted([5, 2, 8, 1, 9]))

# Solicitar ao usuário um elemento para buscar
elemento = int(input("Digite o elemento que deseja buscar: ")) 

# Buscar o elemento
resultado = bs.search(elemento)

# Verificar o resultado
if resultado != -1:
    print(f"Elemento encontrado no índice {resultado}")
else:
    print("Elemento não encontrado")