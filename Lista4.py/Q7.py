def contar_digitos(numero):
    if numero == 0:
        return 1
    contador = 0
    n = abs(numero)
    while n > 0:
        n = n // 10
        contador = contador + 1
    return contador

num = int(input("Digite um número inteiro: "))
print(f"O número {num} tem {contar_digitos(num)} dígito(s)")