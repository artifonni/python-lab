produtos = [
    ("Arroz", 25.90),
    ("Feijão", 8.50),
    ("Macarrão", 4.99),
    ("Óleo", 7.89),
    ("Açúcar", 5.49)
]

produtos_ordenados = sorted(produtos, key=lambda produto: produto[1], reverse=True)

print("***** Produtos Ordenados por Preço *****\n")

for nome, preco in produtos_ordenados:
    print(f"{nome}: R$ {preco:.2f}")