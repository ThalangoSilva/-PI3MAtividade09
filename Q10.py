limite = float(input("Orçamento disponível: R$ "))
gasto_total = 0

while True:
    valor_gasto = float(input("Registre um gasto (negativo encerra): R$ "))
    if valor_gasto < 0:
        print("Registro finalizado.")
        break
    if gasto_total + valor_gasto > limite:
        print("ATENÇÃO! Orçamento estourado!")
        break
    gasto_total = gasto_total + valor_gasto

print(f"Total gasto: R$ {gasto_total:.2f}")
print(f"Saldo restante: R$ {limite - gasto_total:.2f}")