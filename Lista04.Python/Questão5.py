def palindromo(string):
    return string == string[::-1]

s = input("Texto: ")
if palindromo(s):
    print(f"'{s}' é palíndromo")
else:
    print(f"'{s}' não é palíndromo")