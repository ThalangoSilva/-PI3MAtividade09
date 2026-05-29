vendas = []
for i in range(1, 7):
    valor = float(input(f"Vendas do mês {i}: R$ "))
    vendas.append(valor)

total = sum(vendas)
media = total / 6
acima = 0

for v in vendas:
    if v > media:
        acima = acima + 1

print(f"Total: R$ {total:.2f}")
print(f"Média mensal: R$ {media:.2f}")
print(f"Meses acima da média: {acima}")