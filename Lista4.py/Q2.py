def calcular_raiz(radicando, ordem):
    return radicando ** (1/ordem)

n = float(input("Radicando: "))
x = float(input("Ordem da raiz: "))
print(f"Raiz: {calcular_raiz(n, x)}")