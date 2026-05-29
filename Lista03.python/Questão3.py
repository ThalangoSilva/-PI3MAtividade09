acumulador = 0
for cont in range(20):
    valor = float(input(f"Valor {cont+1}: "))
    acumulador += valor
media_final = acumulador / 20
print("Média =", media_final)