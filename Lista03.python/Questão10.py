total_vendas = 0
lista_vendas = []

for mes in range(6):
    venda = float(input(f"Vendas mês {mes+1}: "))
    lista_vendas.append(venda)
    total_vendas += venda

media_mensal = total_vendas / 6
contagem_acima = 0

for valor in lista_vendas:
    if valor > media_mensal:
        contagem_acima += 1

print("Total vendido:", total_vendas)
print("Média:", media_mensal)
print("Meses acima da média:", contagem_acima)