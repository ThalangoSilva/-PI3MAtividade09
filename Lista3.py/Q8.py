n = input("Digite um número: ")
d = input("Digite um dígito (0 a 9): ")

contador = 0
for digito in n:
    if digito == d:
        contador = contador + 1

print(f"O dígito {d} aparece {contador} vezes em {n}")