numeros = []
for cont in range(5):
    valor = float(input(f"Número {cont+1}: "))
    numeros.append(valor)

maior = max(numeros)
menor = min(numeros)
media = sum(numeros) / 5

print("Maior:", maior)
print("Menor:", menor)
print("Média:", media)