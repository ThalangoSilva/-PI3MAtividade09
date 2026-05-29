escolha = 0
while escolha != 3:
    print("\n--- MENU ---")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Encerrar")
    escolha = int(input("Sua opção: "))
    
    if escolha == 1:
        v1 = float(input("Valor 1: "))
        v2 = float(input("Valor 2: "))
        print(f"Resultado = {v1 + v2}")
    elif escolha == 2:
        v1 = float(input("Valor 1: "))
        v2 = float(input("Valor 2: "))
        print(f"Resultado = {v1 - v2}")
    elif escolha == 3:
        print("Até logo!")
    else:
        print("Opção inválida!")