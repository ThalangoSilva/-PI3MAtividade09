def quantidade_digitos(n):
    if n == 0:
        return 1
    count = 0
    valor = abs(n)
    while valor > 0:
        valor = valor // 10
        count += 1
    return count

numero = int(input("Número: "))
print(f"Dígitos: {quantidade_digitos(numero)}")