s = 0
n = int(input("Número (0 termina): "))
while n != 0:
    s = s + n
    n = int(input("Próximo número: "))
print("Total acumulado:", s)