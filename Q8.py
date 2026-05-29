a = int(input("Primeiro número: "))
b = int(input("Segundo número: "))
while a <= b:
    if a % 2 == 0:
        print(a, end=" ")
    a = a + 1