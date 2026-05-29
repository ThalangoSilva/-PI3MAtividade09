def contar_divisiveis_por_5(n):
    contador = 0
    for i in range(1, n + 1):
        if i % 5 == 0:
            contador = contador + 1
    return contador

num = int(input("Digite n: "))
print(f"Divisíveis por 5 entre 1 e {num}: {contar_divisiveis_por_5(num)}")