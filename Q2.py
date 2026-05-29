limite = int(input("Digite o valor limite: "))
cont = 1
acumulador = 0
while cont <= limite:
    acumulador = acumulador + cont
    cont = cont + 1
print("Resultado da soma:", acumulador)