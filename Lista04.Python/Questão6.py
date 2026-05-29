def divisiveis_5(limite):
    quantidade = 0
    for x in range(1, limite + 1):
        if x % 5 == 0:
            quantidade += 1
    return quantidade

n = int(input("Número: "))
print(f"Quantidade: {divisiveis_5(n)}")