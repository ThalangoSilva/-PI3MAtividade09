def raiz(numero, indice):
    resultado = numero ** (1/indice)
    return resultado

r = float(input("Valor: "))
o = float(input("Ordem: "))
print(f"Resultado: {raiz(r, o)}")