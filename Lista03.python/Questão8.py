numero = str(input("Número: "))
digito_procurado = input("Dígito a contar: ")

quantas = 0
for letra in numero:
    if letra == digito_procurado:
        quantas = quantas + 1

print(f"Ocorrências: {quantas}")