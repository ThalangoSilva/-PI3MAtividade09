soma = 0
for i in range(1, 21):
    numero = float(input(f"Digite o {i}º número: "))
    soma = soma + numero
media = soma / 20
print(f"Média: {media:.2f}")