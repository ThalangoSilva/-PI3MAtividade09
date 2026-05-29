def calcular_area(lado):
    area = lado * lado
    return area

base = float(input("Digite o lado: "))
print(f"Área = {calcular_area(base)}")