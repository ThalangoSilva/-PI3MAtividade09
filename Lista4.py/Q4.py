def numero_perfeito(num):
    soma = 0
    for i in range(1, num):
        if num % i == 0:
            soma = soma + i
    return soma == num

n = int(input("Digite um número: "))
if numero_perfeito(n):
    print(f"{n} é um número perfeito!")
else:
    print(f"{n} não é um número perfeito.")