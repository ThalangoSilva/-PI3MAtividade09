h = int(input("Quantas horas? "))
prod_total = 0
cont = 1
while cont <= h:
    peca = int(input(f"Hora {cont}: "))
    prod_total = prod_total + peca
    cont = cont + 1
media = prod_total / h
print("Total:", prod_total)
print("Média:", media)