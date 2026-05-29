soma_consumo = 0
maior = -1
produto_maior = 0

for p in range(1, 8):
    kg = float(input(f"Produto {p} - kg: "))
    soma_consumo += kg
    
    if kg > maior:
        maior = kg
        produto_maior = p

print(f"Total consumido: {soma_consumo} kg")
print(f"Produto {produto_maior} é o que mais consome: {maior} kg")