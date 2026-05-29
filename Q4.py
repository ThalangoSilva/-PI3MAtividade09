idade = int(input("Qual sua idade? "))
while idade < 0 or idade > 150:
    print("Valor incorreto!")
    idade = int(input("Digite novamente: "))
print("Idade registrada:", idade)
