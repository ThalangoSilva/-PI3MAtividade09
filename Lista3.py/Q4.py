maior = None
menor = None
soma = 0

for i in range(1, 6):
    num = float(input(f"Digite o {i}º número: "))
    soma += num
    
    if i == 1:
        maior = num
        menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num

media = soma / 5
print(f"Maior: {maior}")
print(f"Menor: {menor}")
print(f"Média: {media:.2f}")