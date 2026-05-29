total = 0
maior_consumo = 0
produto_mais_consome = 0

for i in range(1, 8):
    consumo = float(input(f"Consumo do produto {i} (kg): "))
    total = total + consumo
    
    if consumo > maior_consumo:
        maior_consumo = consumo
        produto_mais_consome = i

print(f"Consumo total: {total} kg")
print(f"Produto que mais consome: {produto_mais_consome}")
print(f"Consumo: {maior_consumo} kg")