def verificar_numero_perfeito(n):
    soma_divisores = 0
    for divisor in range(1, n):
        if n % divisor == 0:
            soma_divisores += divisor
    return soma_divisores == n

num = int(input("Informe um número: "))
if verificar_numero_perfeito(num):
    print(f"{num} é perfeito")
else:
    print(f"{num} não é perfeito")