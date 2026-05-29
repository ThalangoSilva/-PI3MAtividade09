def verificar_palindromo(texto):
    invertido = ""
    for letra in texto:
        invertido = letra + invertido
    return texto == invertido

palavra = input("Digite uma palavra ou frase: ")
if verificar_palindromo(palavra):
    print("É palíndromo!")
else:
    print("Não é palíndromo.")